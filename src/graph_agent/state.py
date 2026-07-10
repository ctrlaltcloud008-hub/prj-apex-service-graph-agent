"""Graph agent state definitions using LangGraph TypedDict."""

from __future__ import annotations

import typing

from langchain import messages
from langgraph.graph.message import add_messages


class AgentState(typing.TypedDict):
    """State maintained across LangGraph node invocations.

    Attributes:
        messages: Chat message history accumulated across nodes.
        pending_mutation: Optional mutation awaiting application.
    """

    messages: typing.Annotated[list[messages.AnyMessage], add_messages]
    pending_mutation: dict | None
