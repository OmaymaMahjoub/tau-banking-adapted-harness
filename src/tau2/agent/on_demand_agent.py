"""Single banking agent that loads rules and tool details only when they matter.

Two files of the banking_knowledge domain stay out of the prompt at first:

* ``prompts/components/human_transfer.md``, the human-transfer rules. Loaded when
  a customer message asks for a human, or the agent drafts a transfer.
* ``prompts/components/hidden_tool_details.md``, one card per hidden
  (discoverable) tool. A card is loaded when the agent unlocks the tool, or drafts
  a call to it or gives it to the customer.

A draft that transfers, or uses a hidden tool, before the agent has seen the
matching text is held: it never reaches the environment, and the agent decides
again with the text. Unlocking is not held, because it changes nothing.

Loaded text stays for the rest of the conversation.
"""

import re
from typing import Optional

from loguru import logger

from tau2.agent.base_agent import ValidAgentInputMessage
from tau2.agent.llm_agent import LLMAgent, LLMAgentState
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

TRANSFER_TOOL_NAME = "transfer_to_human_agents"
UNLOCK_TOOL_NAME = "unlock_discoverable_agent_tool"
# Tools that act on a hidden tool -> the argument holding the hidden tool's name.
HIDDEN_TOOL_ARGUMENT = {
    UNLOCK_TOOL_NAME: "agent_tool_name",
    "call_discoverable_agent_tool": "agent_tool_name",
    "give_discoverable_user_tool": "discoverable_tool_name",
}

_HUMAN = (
    r"(?:humans?|(?:real|live|actual) (?:person|agent|human)|representative"
    r"|supervisor|(?<!account )manager|specialist|someone)"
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
            r"(?:human|supervisor|manager|representative|real person|live agent)\b",
            r"\b(?:human|live) (?:agent|representative|specialist|being)\b",
            r"\bescalate (?:this|it|me|my)\b",
            r"\bsomeone else (?:needs to|has to|should|can|who)\b",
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


def asks_for_human(text: Optional[str]) -> bool:
    """Whether a customer message appears to ask for a human agent."""
    return bool(text and HUMAN_REQUEST_PATTERN.search(text.replace("’", "'")))


def is_transfer(message: AssistantMessage) -> bool:
    """Whether an assistant message calls the human-transfer tool."""
    return any(call.name == TRANSFER_TOOL_NAME for call in message.tool_calls or [])


def hidden_tools_used(message: AssistantMessage, unlock: bool) -> list[str]:
    """Hidden tools a message unlocks, or (``unlock=False``) calls or gives."""
    names = []
    for call in message.tool_calls or []:
        argument = HIDDEN_TOOL_ARGUMENT.get(call.name)
        if argument and (call.name == UNLOCK_TOOL_NAME) == unlock:
            names.append(str(call.arguments.get(argument, "")))
    return names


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


class OnDemandAgent(LLMAgent[OnDemandAgentState]):
    """``LLMAgent`` that sees transfer rules and tool details once relevant."""

    def __init__(self, *args, transfer_rules: str, tool_details: str, **kwargs):
        """Initialize the agent.

        Args:
            transfer_rules: Text of the human-transfer rules.
            tool_details: Text of the hidden tool details file.
            *args: Passed to ``LLMAgent``.
            **kwargs: Passed to ``LLMAgent``.
        """
        super().__init__(*args, **kwargs)
        self.transfer_rules = transfer_rules.strip()
        self.cards_intro, self.cards = parse_tool_cards(tool_details)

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
                state.transfer_rules_loaded |= is_transfer(message)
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
        if is_transfer(draft) and not state.transfer_rules_loaded:
            state.transfer_rules_loaded = True
            actions.append("transfer the customer")
        for name in self._load_cards(hidden_tools_used(draft, unlock=False), state):
            actions.append(f"use `{name}`")
        return actions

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

        draft = self._call_llm(state)
        # Ends because every round loads something that was not loaded before.
        while held := self._load_for_draft(draft, state):
            logger.info(f"On demand: held a draft that tried to {held}")
            retry = self._call_llm(state, held)
            # The dropped draft was still paid for.
            if draft.cost is not None:
                retry.cost = (retry.cost or 0.0) + draft.cost
            draft = retry

        if unlocked := self._load_cards(hidden_tools_used(draft, unlock=True), state):
            logger.info(f"On demand: loaded details for {unlocked}")
        return draft

    def _call_llm(
        self, state: OnDemandAgentState, held: Optional[list[str]] = None
    ) -> AssistantMessage:
        """Call the LLM, adding the loaded text to the system prompt."""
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
        if held:
            blocks.append(HELD_BLOCK.format(actions=" and ".join(held)))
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


def create_on_demand_agent(tools, domain_policy, **kwargs):
    """Factory function for OnDemandAgent (banking_knowledge only).

    Args:
        tools: Environment tools the agent can call.
        domain_policy: Policy text the agent must follow.
        **kwargs: Additional arguments. Supports:
            - llm (str): LLM model name.
            - llm_args (dict): Additional LLM arguments.
    """
    # Imported here so other domains do not load the banking retrieval code.
    from tau2.domains.banking_knowledge.retrieval import load_component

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
    )
