"""LangGraph node definitions for the graph agent."""

from __future__ import annotations

import langchain_google_genai

from graph_agent import config, state

settings = config.Settings()


model = langchain_google_genai.ChatGoogleGenerativeAI(
    model=settings.MODEL_NAME,
    project=settings.GOOGLE_CLOUD_PROJECT,
    location=settings.GOOGLE_CLOUD_LOCATION,
    temperature=0.1,
)


def agent_node(state: state.AgentState) -> dict[str, list]:
    """Invoke the LLM and return the response as a new message."""
    response = model.invoke(state["messages"])
    return {"messages": [response]}
