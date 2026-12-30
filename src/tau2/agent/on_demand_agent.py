"""Single banking agent that loads rules and tool details only when they matter.

Two files of the banking_knowledge domain stay out of the prompt at first:

* ``prompts/components/human_transfer.md``, the human-transfer rules. Loaded when
  a customer message asks for a human, or the agent drafts a transfer or a reply
  that offers, refuses or mentions one.
* ``prompts/components/hidden_tool_details.md``, one card per hidden
  (discoverable) tool. A card is loaded when the agent unlocks the tool, or drafts
  a call to it or gives it to the customer.

A draft that transfers, or uses a hidden tool, before the agent has seen the
matching text is held: it never reaches the environment, and the agent decides
again with the text. Unlocking is not held, because it changes nothing.

Loaded text stays for the rest of the conversation.

Verification is off in ``on_demand_agent``. Each variant below adds one step to the
one before it, so runs can show which step helps:

* ``on_demand_checks_agent``: code checks before medium and high-risk actions.
* ``on_demand_review_agent``: also a model review before high-risk actions.
* ``on_demand_verified_agent``: also a model review of replies that make a claim.

A draft that fails is held in the same way as above. The number of holds is limited,
so verification cannot block the conversation.
"""

import re
from typing import Optional

from loguru import logger

from tau2.agent.action_checks import ActionChecker, action_key, resolve_action
from tau2.agent.base_agent import ValidAgentInputMessage
from tau2.agent.llm_agent import LLMAgent, LLMAgentState
from tau2.agent.model_review import ModelReviewer, makes_claim
from tau2.data_model.message import (
    AssistantMessage,
    Message,
    MultiToolMessage,
    SystemMessage,
    UserMessage,
)
from tau2.utils.llm_utils import generate

TRANSFER_RULES_COMPONENT = "human_transfer"
TOOL_DETAILS_COMPONENT = "hidden_tool_details"
# Policy text the reviewing model gets.
REVIEW_POLICY = ("policy_header", "additional_instructions")

TRANSFER_TOOL_NAME = "transfer_to_human_agents"
UNLOCK_TOOL_NAME = "unlock_discoverable_agent_tool"
# Tools that act on a hidden tool -> the argument holding the hidden tool's name.
HIDDEN_TOOL_ARGUMENT = {
    UNLOCK_TOOL_NAME: "agent_tool_name",
    "call_discoverable_agent_tool": "agent_tool_name",
    "give_discoverable_user_tool": "discoverable_tool_name",
}

_HUMAN = (
    r"(?:humans?|(?:(?:real|live|actual|different|another) )?(?:person|agent)"
    r"|representative|supervisor|(?<!account )manager|specialist|someone|somebody)"
)
# Deliberately broad: a false match only shows the rules early, whereas a miss
# leaves the agent without them.
HUMAN_REQUEST_PATTERN = re.compile(
    "|".join(
        [
            # "transfer me", but not "transfer me the money"
            r"\btransfer(?:red)? me\b(?! (?:the|my|some|\$))",
            r"\b(?:speak|talk|chat) (?:to|with)\b[^.?!\n]{0,30}\b" + _HUMAN + r"\b",
            r"\b(?:connect|get|put|pass|send) me\b[^.?!\n]{0,30}\b" + _HUMAN + r"\b",
            r"\b(?:want|need|get|have) (?:a|an|your|the) "
            r"(?:human|supervisor|manager|representative|(?:real |actual )?person"
            r"|live agent)\b",
            r"\b(?:want|need) (?:someone|somebody) (?:who|that|to)\b",
            r"\b(?:human|live) (?:agent|representative|specialist|being)\b",
            r"\bescalate (?:this|it|me|my)\b",
            r"\bsomeone else (?:needs to|has to|should|can|who)\b",
        ]
    ),
    re.IGNORECASE,
)

# Replies about handing the customer over, whether offering, refusing or promising it.
TRANSFER_REPLY_PATTERN = re.compile(
    "|".join(
        [
            r"\b(?:transfer|escalat|connect|refer|hand)\w* (?:you|this|your "
            r"(?:case|request|issue))\b[^.?!\n]{0,30}\b(?:to|with|over)\b",
            r"\btransfer(?:red|ring)? you\b",
            r"\b(?:human|live) (?:agent|representative|specialist)\b",
            r"\b(?:supervisor|security team)\b",
        ]
    ),
    re.IGNORECASE,
)

TRANSFER_BLOCK = """
<human_transfer_rules>
{rules}
</human_transfer_rules>
<human_transfer_status>
Customer messages so far that appear to ask for a human: {count}. This is an automatic text match, so check it against the conversation.
</human_transfer_status>
""".strip()

TOOLS_BLOCK = """
<hidden_tool_details>
{intro}

{cards}
</hidden_tool_details>
""".strip()

HELD_BLOCK = """
<held_message>
You just tried to {actions} before seeing the matching instructions. Nothing in that message was sent, including any other tool calls in it. Check it against the instructions above, do any missing look-ups first, then try again or choose another step. The customer has not seen any of this.
</held_message>
""".strip()

FAILED_CHECKS_BLOCK = """
<failed_checks>
You just tried an action that did not pass these checks:
{problems}

Nothing in that message was sent, including any other tool calls in it. Do what is missing first, then decide again using the results. Results of calls made in the same message do not count, because you had not seen them yet. The customer has not seen any of this, so do not mention it.
</failed_checks>
""".strip()

FAILED_REPLY_BLOCK = """
<failed_reply_check>
You were about to send the customer this reply:
<draft_reply>
{reply}
</draft_reply>

A check before sending found:
{problems}

The reply was not sent. Do any missing look-up, search or action first. Otherwise send a corrected reply. The customer has not seen any of this, so do not mention it.
</failed_reply_check>
""".strip()

# After this many holds an unchanged action goes through, so a check that does not
# fit an unusual case cannot block the conversation.
MAX_HOLDS_PER_ACTION = 2
MAX_CHECK_HOLDS_PER_TURN = 3


def asks_for_human(text: Optional[str]) -> bool:
    """Whether a customer message appears to ask for a human agent."""
    return bool(text and HUMAN_REQUEST_PATTERN.search(text.replace("’", "'")))


def is_transfer(message: AssistantMessage) -> bool:
    """Whether an assistant message calls the human-transfer tool."""
    return any(call.name == TRANSFER_TOOL_NAME for call in message.tool_calls or [])


def discusses_transfer(message: AssistantMessage) -> bool:
    """Whether a reply offers, refuses or mentions a transfer to a human."""
    if message.tool_calls or not message.content:
        return False
    text = re.sub(r"[*_`]", "", message.content.replace("’", "'"))
    return bool(TRANSFER_REPLY_PATTERN.search(text))


def hidden_tools_used(message: AssistantMessage, unlock: bool) -> list[str]:
    """Hidden tools a message unlocks, or (``unlock=False``) calls or gives."""
    names = []
    for call in message.tool_calls or []:
        argument = HIDDEN_TOOL_ARGUMENT.get(call.name)
        if argument and (call.name == UNLOCK_TOOL_NAME) == unlock:
            names.append(str(call.arguments.get(argument, "")))
    return names


def bullets(items: list[str]) -> str:
    """Items as a Markdown list."""
    return "\n".join(f"- {item}" for item in items)


def add_cost(message: AssistantMessage, cost: Optional[float]) -> None:
    """Add the cost of an extra model call to a message."""
    if cost is not None:
        message.cost = (message.cost or 0.0) + cost


def parse_tool_cards(text: str) -> tuple[str, dict[str, str]]:
    """Split the details file into its introduction and one card per tool.

    A card starts with ``### name``. Closely related tools share one card,
    ``### name_a, name_b``, so loading either one shows both.
    """
    intro, *sections = re.split(r"^### ", text, flags=re.MULTILINE)
    cards = {}
    for section in sections:
        heading = section.split("\n", 1)[0]
        for name in heading.split(","):
            cards[name.strip()] = "### " + section.strip()
    return intro.strip(), cards


class OnDemandAgentState(LLMAgentState):
    """LLM agent state plus what has been loaded so far."""

    human_request_count: int = 0
    transfer_rules_loaded: bool = False
    loaded_cards: list[str] = []
    action_holds: dict[str, int] = {}
    # Whether a reply was already held since the last customer message.
    reply_held: bool = False


class OnDemandAgent(LLMAgent[OnDemandAgentState]):
    """``LLMAgent`` that sees transfer rules and tool details once relevant."""

    def __init__(
        self,
        *args,
        transfer_rules: str,
        tool_details: str,
        action_checker: Optional[ActionChecker] = None,
        action_reviewer: Optional[ModelReviewer] = None,
        reply_reviewer: Optional[ModelReviewer] = None,
        **kwargs,
    ):
        """Initialize the agent.

        Args:
            transfer_rules: Text of the human-transfer rules.
            tool_details: Text of the hidden tool details file.
            action_checker: Checks actions before they run. None switches it off.
            action_reviewer: Reviews high-risk actions. Needs ``action_checker``,
                which holds the risk levels. None switches it off.
            reply_reviewer: Reviews replies that make a claim. None switches it off.
            *args: Passed to ``LLMAgent``.
            **kwargs: Passed to ``LLMAgent``.
        """
        super().__init__(*args, **kwargs)
        if action_reviewer is not None and action_checker is None:
            raise ValueError("action_reviewer requires action_checker")
        self.transfer_rules = transfer_rules.strip()
        self.cards_intro, self.cards = parse_tool_cards(tool_details)
        self.action_checker = action_checker
        self.action_reviewer = action_reviewer
        self.reply_reviewer = reply_reviewer

    def get_init_state(
        self, message_history: Optional[list[Message]] = None
    ) -> OnDemandAgentState:
        """Get the initial state, loading what the history already calls for."""
        base = super().get_init_state(message_history)
        state = OnDemandAgentState(
            system_messages=base.system_messages, messages=base.messages
        )
        for message in state.messages:
            if isinstance(message, UserMessage):
                self._count_human_request(message, state)
            elif isinstance(message, AssistantMessage):
                state.transfer_rules_loaded |= is_transfer(
                    message
                ) or discusses_transfer(message)
                for unlock in (True, False):
                    self._load_cards(hidden_tools_used(message, unlock), state)
        return state

    def _count_human_request(
        self, message: UserMessage, state: OnDemandAgentState
    ) -> None:
        """Count a request for a human, and load the transfer rules for it."""
        if asks_for_human(message.content):
            state.human_request_count += 1
            state.transfer_rules_loaded = True
            logger.info(f"On demand: human request #{state.human_request_count}")

    def _load_cards(self, names: list[str], state: OnDemandAgentState) -> list[str]:
        """Load the cards not seen yet. Returns the tools they were loaded for."""
        new = []
        for name in names:
            card = self.cards.get(name)
            if card is not None and card not in state.loaded_cards:
                state.loaded_cards.append(card)
                new.append(name)
        return new

    def _load_for_draft(
        self, draft: AssistantMessage, state: OnDemandAgentState
    ) -> list[str]:
        """Load what a draft needed but had not seen. Returns the held actions."""
        actions = []
        if not state.transfer_rules_loaded:
            if is_transfer(draft):
                actions.append("transfer the customer")
            elif discusses_transfer(draft):
                actions.append("tell the customer about a transfer to a human")
            state.transfer_rules_loaded = bool(actions)
        for name in self._load_cards(hidden_tools_used(draft, unlock=False), state):
            actions.append(f"use `{name}`")
        return actions

    def _check_actions(
        self, draft: AssistantMessage, state: OnDemandAgentState
    ) -> list[str]:
        """Check a draft's actions. Returns the problems that should hold it."""
        if self.action_checker is None:
            return []
        problems = []
        failed = self.action_checker.check(draft, state.messages)
        for key, action_problems in failed.items():
            holds = state.action_holds.get(key, 0)
            if holds >= MAX_HOLDS_PER_ACTION:
                logger.warning(f"Action check: let through {key}: {action_problems}")
                continue
            state.action_holds[key] = holds + 1
            problems.extend(action_problems)
        return problems

    def _review_actions(
        self, draft: AssistantMessage, state: OnDemandAgentState
    ) -> list[str]:
        """Have a model review high-risk actions. Returns the problems found."""
        if self.action_reviewer is None:
            return []
        calls = self.action_checker.high_risk_calls(draft)
        if not calls:
            return []
        key = "review " + " | ".join(
            sorted(action_key(*resolve_action(call)) for call in calls)
        )
        if state.action_holds.get(key, 0) >= MAX_HOLDS_PER_ACTION:
            logger.warning(f"Action review: let through after repeated holds: {key}")
            return []
        review = self.action_reviewer.review_actions(
            draft, calls, state.messages, self._loaded_text(state)
        )
        add_cost(draft, review.cost)
        if review.problems:
            state.action_holds[key] = state.action_holds.get(key, 0) + 1
        return review.problems

    def _review_reply(
        self, draft: AssistantMessage, state: OnDemandAgentState
    ) -> list[str]:
        """Have a model review a reply with claims. Returns the problems found.

        A reply is held at most once per customer message.
        """
        if self.reply_reviewer is None or draft.tool_calls or state.reply_held:
            return []
        if not makes_claim(draft.content):
            return []
        review = self.reply_reviewer.review_reply(
            draft, state.messages, self._loaded_text(state)
        )
        add_cost(draft, review.cost)
        state.reply_held = bool(review.problems)
        return review.problems

    def _generate_next_message(
        self, message: ValidAgentInputMessage, state: OnDemandAgentState
    ) -> AssistantMessage:
        """Generate the next message, holding drafts that lack instructions."""
        if isinstance(message, UserMessage) and message.is_audio:
            raise ValueError("User message cannot be audio. Use VoiceLLMAgent instead.")
        if isinstance(message, MultiToolMessage):
            state.messages.extend(message.tool_messages)
        else:
            state.messages.append(message)
        if isinstance(message, UserMessage):
            self._count_human_request(message, state)
            state.reply_held = False

        draft = self._call_llm(state)
        # Ends because a round loads something that was not loaded before, uses up one
        # of a limited number of check holds, or holds the one reply it may hold.
        check_holds = 0
        while True:
            held = self._load_for_draft(draft, state)
            problems = []
            if check_holds < MAX_CHECK_HOLDS_PER_TURN:
                problems = self._check_actions(draft, state)
                # Skip the paid review when the draft is held anyway.
                if not held and not problems:
                    problems = self._review_actions(draft, state)
                check_holds += bool(problems)
            reply_problems = self._review_reply(draft, state)
            if not held and not problems and not reply_problems:
                break

            blocks = []
            if held:
                logger.info(f"On demand: held a draft that tried to {held}")
                blocks.append(HELD_BLOCK.format(actions=" and ".join(held)))
            if problems:
                logger.info(f"Action check: held a draft: {problems}")
                blocks.append(FAILED_CHECKS_BLOCK.format(problems=bullets(problems)))
            if reply_problems:
                logger.info(f"Reply check: held a reply: {reply_problems}")
                blocks.append(
                    FAILED_REPLY_BLOCK.format(
                        reply=draft.content, problems=bullets(reply_problems)
                    )
                )
            retry = self._call_llm(state, blocks)
            # The dropped draft was still paid for.
            add_cost(retry, draft.cost)
            draft = retry

        if unlocked := self._load_cards(hidden_tools_used(draft, unlock=True), state):
            logger.info(f"On demand: loaded details for {unlocked}")
        return draft

    def _loaded_blocks(self, state: OnDemandAgentState) -> list[str]:
        """The transfer rules and tool details loaded so far."""
        blocks = []
        if state.transfer_rules_loaded:
            blocks.append(
                TRANSFER_BLOCK.format(
                    rules=self.transfer_rules, count=state.human_request_count
                )
            )
        if state.loaded_cards:
            blocks.append(
                TOOLS_BLOCK.format(
                    intro=self.cards_intro, cards="\n\n".join(state.loaded_cards)
                )
            )
        return blocks

    def _loaded_text(self, state: OnDemandAgentState) -> str:
        """The loaded blocks as one text, for a reviewer."""
        return "\n\n".join(self._loaded_blocks(state))

    def _call_llm(
        self, state: OnDemandAgentState, hold_blocks: Optional[list[str]] = None
    ) -> AssistantMessage:
        """Call the LLM, adding the loaded text and any hold to the system prompt."""
        blocks = self._loaded_blocks(state) + (hold_blocks or [])
        system_messages = state.system_messages + [
            SystemMessage(role="system", content=block) for block in blocks
        ]
        return generate(
            model=self.llm,
            tools=self.tools,
            messages=system_messages + state.messages,
            call_name="agent_response",
            **self.llm_args,
        )


def create_on_demand_agent(
    tools,
    domain_policy,
    check_actions: bool = False,
    review_actions: bool = False,
    review_replies: bool = False,
    **kwargs,
):
    """Factory function for OnDemandAgent (banking_knowledge only).

    Args:
        tools: Environment tools the agent can call.
        domain_policy: Policy text the agent must follow.
        check_actions: Run the code checks before medium and high-risk actions.
        review_actions: Also have a model review high-risk actions.
        review_replies: Have a model review replies that make a claim.
        **kwargs: Additional arguments. Supports:
            - llm (str): LLM model name, also used for the reviews.
            - llm_args (dict): Additional LLM arguments.
    """
    # Imported here so other domains do not load the banking retrieval code.
    from tau2.domains.banking_knowledge.retrieval import TOOL_RISK_PATH, load_component

    reviewer = None
    if review_actions or review_replies:
        reviewer = ModelReviewer(
            llm=kwargs.get("llm"),
            llm_args=kwargs.get("llm_args") or {},
            policy="\n\n".join(load_component(name) for name in REVIEW_POLICY),
        )
    return OnDemandAgent(
        tools=tools,
        domain_policy=domain_policy,
        llm=kwargs.get("llm"),
        llm_args=kwargs.get("llm_args"),
        additional_stop_tool_names=kwargs.get(
            "additional_stop_tool_names", frozenset()
        ),
        transfer_rules=load_component(TRANSFER_RULES_COMPONENT),
        tool_details=load_component(TOOL_DETAILS_COMPONENT),
        action_checker=(
            ActionChecker.from_file(TOOL_RISK_PATH) if check_actions else None
        ),
        action_reviewer=reviewer if review_actions else None,
        reply_reviewer=reviewer if review_replies else None,
    )


def create_on_demand_checks_agent(tools, domain_policy, **kwargs):
    """OnDemandAgent with the code checks on."""
    return create_on_demand_agent(tools, domain_policy, check_actions=True, **kwargs)


def create_on_demand_review_agent(tools, domain_policy, **kwargs):
    """OnDemandAgent with the code checks and the action review on."""
    return create_on_demand_agent(
        tools, domain_policy, check_actions=True, review_actions=True, **kwargs
    )


def create_on_demand_verified_agent(tools, domain_policy, **kwargs):
    """OnDemandAgent with every verification step on."""
    return create_on_demand_agent(
        tools,
        domain_policy,
        check_actions=True,
        review_actions=True,
        review_replies=True,
        **kwargs,
    )
