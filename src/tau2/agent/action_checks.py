"""Code checks on an agent's actions before they reach the environment.

Every tool has a risk level in the domain's ``tool_risk.json``:

* ``low``: no check.
* ``medium`` and ``high``: the customer is verified, the required look-ups were
  done, and every ID in the arguments came from a tool result.

A tool with no level counts as high. The checks read only the conversation the agent
itself sees. They cover whether a look-up happened, not whether its result allows the
action.
"""

import json
import re
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, TypeAdapter

from tau2.data_model.message import AssistantMessage, Message, ToolCall, ToolMessage

VERIFICATION_TOOL = "log_verification"
# Tools that act on another tool -> the argument holding that tool's name.
WRAPPER_TOOLS = {
    "call_discoverable_agent_tool": "agent_tool_name",
    "give_discoverable_user_tool": "discoverable_tool_name",
}
# Their results are documents or tool descriptions, where an ID is only an example.
NOT_CUSTOMER_DATA = {
    "shell",
    "grep",
    "KB_search",
    "KB_search_bm25",
    "KB_search_dense",
    "unlock_discoverable_agent_tool",
    "give_discoverable_user_tool",
}
FAILURE_PREFIXES = ("Error", "Failed")


class ToolRisk(BaseModel):
    """Risk level of one tool, and what must happen before it runs."""

    model_config = ConfigDict(extra="forbid")

    level: Literal["low", "medium", "high"]
    why: str
    lookups: list[str] = []
    # Set where the bank's procedure does not require a verified customer. IDs are
    # not checked either, since there may be no customer record to compare with.
    no_verification: bool = False


UNRATED = ToolRisk(level="high", why="No risk level recorded")


def resolve_action(call: ToolCall) -> tuple[str, dict]:
    """The tool a call really runs and its arguments, looking inside wrappers."""
    name_argument = WRAPPER_TOOLS.get(call.name)
    if name_argument is None:
        return call.name, call.arguments
    arguments = call.arguments.get("arguments") or {}
    if isinstance(arguments, str):
        try:
            arguments = json.loads(arguments)
        except json.JSONDecodeError:
            arguments = {}  # The environment reports the bad JSON to the agent.
    if not isinstance(arguments, dict):
        arguments = {}
    return str(call.arguments.get(name_argument, "")), arguments


def action_key(name: str, arguments: dict) -> str:
    """Identify an action, so that repeating it unchanged can be recognised."""
    return f"{name} {json.dumps(arguments, sort_keys=True, default=str)}"


def successful_results(messages: list[Message]) -> list[tuple[str, str]]:
    """(tool name, result text) for each of the agent's calls that worked."""
    calls = {}
    results = []
    for message in messages:
        if isinstance(message, AssistantMessage):
            for call in message.tool_calls or []:
                calls[call.id] = call
        elif isinstance(message, ToolMessage) and message.id in calls:
            text = message.content or ""
            if message.error or text.startswith(FAILURE_PREFIXES):
                continue
            call = calls[message.id]
            # A gift only offers the tool: the customer has not run it yet.
            gift = call.name == "give_discoverable_user_tool"
            name = call.name if gift else resolve_action(call)[0]
            results.append((name, text))
    return results


class ActionChecker:
    """Checks drafted actions against the conversation so far."""

    def __init__(self, risks: dict[str, ToolRisk]):
        """Initialize the checker with the risk entry of each tool."""
        self.risks = risks

    @classmethod
    def from_file(cls, path: Path) -> "ActionChecker":
        """Load the risk entries from a JSON file."""
        return cls(TypeAdapter(dict[str, ToolRisk]).validate_json(path.read_text()))

    def risk(self, name: str) -> ToolRisk:
        """The risk entry of a tool. Unrated tools count as high."""
        return self.risks.get(name, UNRATED)

    def high_risk_calls(self, draft: AssistantMessage) -> list[ToolCall]:
        """The high-risk calls in a draft."""
        return [
            call
            for call in draft.tool_calls or []
            if self.risk(resolve_action(call)[0]).level == "high"
        ]

    def check(
        self, draft: AssistantMessage, messages: list[Message]
    ) -> dict[str, list[str]]:
        """Check every action in a draft.

        Args:
            draft: The message the agent wants to send.
            messages: The conversation before it.

        Returns:
            Problems for each action that failed, keyed by ``action_key``.
        """
        failed = {}
        results = successful_results(messages)
        for call in draft.tool_calls or []:
            name, arguments = resolve_action(call)
            risk = self.risk(name)
            if risk.level == "low":
                continue
            if problems := self._problems(name, arguments, risk, results):
                failed[action_key(name, arguments)] = problems
        return failed

    def _problems(
        self,
        name: str,
        arguments: dict,
        risk: ToolRisk,
        results: list[tuple[str, str]],
    ) -> list[str]:
        """What is missing before this action may run."""
        done = {tool for tool, _ in results}
        problems = []
        if not risk.no_verification and VERIFICATION_TOOL not in done:
            problems.append(
                f"`{name}`: the customer is not verified yet. Verify them and call "
                f"`{VERIFICATION_TOOL}` first."
            )
        for lookup in risk.lookups:
            if lookup not in done:
                problems.append(f"`{name}`: look this up first with `{lookup}`.")
        if not risk.no_verification:
            data = "\n".join(t for tool, t in results if tool not in NOT_CUSTOMER_DATA)
            for argument, value in arguments.items():
                if not (argument == "id" or argument.endswith("_id")) or not value:
                    continue
                pattern = rf"(?<![\w-]){re.escape(str(value))}(?![\w-])"
                if not re.search(pattern, data):
                    problems.append(
                        f"`{name}`: `{argument}` is {value!r}, which is not in any "
                        "tool result. Look up the correct ID."
                    )
        return problems
