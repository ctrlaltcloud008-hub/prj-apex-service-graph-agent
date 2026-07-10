"""LangGraph state-graph construction and compilation."""

from __future__ import annotations

import typing

from langgraph import graph
from langgraph.checkpoint import memory

from graph_agent import state
from graph_agent.nodes import agent_node


def build_graph() -> typing.Any:
    """Build and compile the agent state graph.

    Returns:
        A compiled LangGraph StateGraph ready for invocation.
    """
    builder = graph.StateGraph(state.AgentState)

    builder.add_node("agent", agent_node)
    builder.set_entry_point("agent")
    builder.add_edge("agent", graph.END)

    checkpointer = memory.MemorySaver()
    return builder.compile(checkpointer=checkpointer)
