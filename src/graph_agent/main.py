"""FastAPI application entrypoint for the Graph Builder Agent.

Exposes health check and serves as the root ASGI app.
"""

from contextlib import asynccontextmanager

import fastapi

from graph_agent import config, routes

settings = config.Settings()


@asynccontextmanager
async def lifespan(_app: fastapi.FastAPI):
    """Manage application startup and shutdown lifecycle."""
    yield


app = fastapi.FastAPI(title="Graph Builder Agent", lifespan=lifespan)
app.include_router(routes.router)


@app.get("/healthz")
async def health() -> dict[str, str]:
    """Return a simple health check response."""
    return {"status": "ok"}
