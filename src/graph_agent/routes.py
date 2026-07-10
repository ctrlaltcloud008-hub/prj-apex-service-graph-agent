"""FastAPI route definitions for the graph agent chat endpoint."""

from __future__ import annotations

import uuid

import fastapi
import pydantic
from langchain_core import messages

from graph_agent import graph

router = fastapi.APIRouter()
compiled_graph = graph.build_graph()


class ChatRequest(pydantic.BaseModel):
    """Request body for the chat endpoint.

    Attributes:
        message: The user's input message.
        thread_id: Optional thread identifier for conversation continuity.
    """

    message: str
    thread_id: str | None = None


class ChatResponse(pydantic.BaseModel):
    """Response body returned after a chat invocation.

    Attributes:
        thread_id: The thread identifier for the conversation.
        response: The AI-generated reply content.
    """

    thread_id: str
    response: str


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """Process a chat message through the LangGraph agent.

    Args:
        request: The chat request containing the message and optional thread_id.

    Returns:
        A ChatResponse with the thread_id and AI reply.
    """
    thread_id = request.thread_id or str(uuid.uuid4())

    run_config = {"configurable": {"thread_id": thread_id}}

    result = await compiled_graph.ainvoke(
        {"messages": [messages.HumanMessage(content=request.message)]},
        config=run_config,
    )

    ai_message = result["messages"][-1]
    content = ai_message.content
    if isinstance(content, list):
        response = "".join(
            b["text"] for b in content if isinstance(b, dict) and b.get("type") == "text"
        )
    else:
        response = content

    return ChatResponse(
        thread_id=thread_id,
        response=response,
    )
