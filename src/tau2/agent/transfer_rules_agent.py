"""LLM agent that loads the human-transfer rules only when a transfer comes up.

The rules live in one file, ``prompts/components/human_transfer.md`` of the
banking_knowledge domain. They stay out of the prompt until either:

* a customer message asks for a human, or
* the agent drafts a ``transfer_to_human_agents`` call. That draft is dropped
  before it reaches the environment, and the agent decides again with the rules.

Once loaded, the rules stay for the rest of the conversation, together with a
running count of the customer's requests.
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

TRANSFER_TOOL_NAME = "transfer_to_human_agents"
TRANSFER_RULES_COMPONENT = "human_transfer"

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

RULES_BLOCK = """
<human_transfer_rules>
{rules}
</human_transfer_rules>
<human_transfer_status>
Customer messages so far that appear to ask for a human: {count}. This is an automatic text match, so check it against the conversation.
{held}</human_transfer_status>
""".strip()

HELD_NOTICE = (
    "You just tried to transfer the customer. That call was not sent. Check it "
    "against the rules above, then transfer again if they allow it, or continue "
    "without transferring. The customer has not seen any of this.\n"
)


def asks_for_human(text: Optional[str]) -> bool:
    """Whether a customer message appears to ask for a human agent."""
    return bool(text and HUMAN_REQUEST_PATTERN.search(text.replace("’", "'")))


def is_transfer(message: AssistantMessage) -> bool:
    """Whether an assistant message calls the human-transfer tool."""
    return any(call.name == TRANSFER_TOOL_NAME for call in message.tool_calls or [])


class TransferRulesAgentState(LLMAgentState):
    """LLM agent state plus what is needed to load the transfer rules."""

    human_request_count: int = 0
    transfer_rules_loaded: bool = False


class TransferRulesAgent(LLMAgent[TransferRulesAgentState]):
    """``LLMAgent`` that sees the transfer rules only once they are relevant."""

    def __init__(self, *args, transfer_rules: str, **kwargs):
        """Initialize the agent.

        Args:
            transfer_rules: Text of the human-transfer rules.
            *args: Passed to ``LLMAgent``.
            **kwargs: Passed to ``LLMAgent``.
        """
        super().__init__(*args, **kwargs)
        self.transfer_rules = transfer_rules.strip()

    def get_init_state(
        self, message_history: Optional[list[Message]] = None
    ) -> TransferRulesAgentState:
        """Get the initial state, counting requests already in the history."""
        base = super().get_init_state(message_history)
        count = sum(
            isinstance(m, UserMessage) and asks_for_human(m.content)
            for m in base.messages
        )
        return TransferRulesAgentState(
            system_messages=base.system_messages,
            messages=base.messages,
            human_request_count=count,
            transfer_rules_loaded=count > 0,
        )

    def _generate_next_message(
        self, message: ValidAgentInputMessage, state: TransferRulesAgentState
    ) -> AssistantMessage:
        """Generate the next message, loading the transfer rules when needed."""
        if isinstance(message, UserMessage) and message.is_audio:
            raise ValueError("User message cannot be audio. Use VoiceLLMAgent instead.")
        if isinstance(message, MultiToolMessage):
            state.messages.extend(message.tool_messages)
        else:
            state.messages.append(message)

        if isinstance(message, UserMessage) and asks_for_human(message.content):
            state.human_request_count += 1
            state.transfer_rules_loaded = True
            logger.info(
                f"Transfer rules: customer request #{state.human_request_count}"
            )

        draft = self._call_llm(state)
        if not is_transfer(draft) or state.transfer_rules_loaded:
            return draft

        logger.info("Transfer rules: held a transfer drafted without the rules")
        state.transfer_rules_loaded = True
        final = self._call_llm(state, held=True)
        # The dropped draft was still paid for.
        if draft.cost is not None:
            final.cost = (final.cost or 0.0) + draft.cost
        return final

    def _call_llm(
        self, state: TransferRulesAgentState, held: bool = False
    ) -> AssistantMessage:
        """Call the LLM, adding the rules to the system prompt if loaded."""
        system_messages = list(state.system_messages)
        if state.transfer_rules_loaded:
            block = RULES_BLOCK.format(
                rules=self.transfer_rules,
                count=state.human_request_count,
                held=HELD_NOTICE if held else "",
            )
            system_messages.append(SystemMessage(role="system", content=block))
        return generate(
            model=self.llm,
            tools=self.tools,
            messages=system_messages + state.messages,
            call_name="agent_response",
            **self.llm_args,
        )


def create_transfer_rules_agent(tools, domain_policy, **kwargs):
    """Factory function for TransferRulesAgent (banking_knowledge only).

    Args:
        tools: Environment tools the agent can call.
        domain_policy: Policy text the agent must follow.
        **kwargs: Additional arguments. Supports:
            - llm (str): LLM model name.
            - llm_args (dict): Additional LLM arguments.
    """
    # Imported here so other domains do not load the banking retrieval code.
    from tau2.domains.banking_knowledge.retrieval import load_component

    return TransferRulesAgent(
        tools=tools,
        domain_policy=domain_policy,
        llm=kwargs.get("llm"),
        llm_args=kwargs.get("llm_args"),
        additional_stop_tool_names=kwargs.get(
            "additional_stop_tool_names", frozenset()
        ),
        transfer_rules=load_component(TRANSFER_RULES_COMPONENT),
    )
