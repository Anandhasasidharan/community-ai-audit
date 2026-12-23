"""FastAPI application — wraps AuditEngine behind an async HTTP API."""

import time
from collections import defaultdict
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from community_ai_audit import __version__
from community_ai_audit.api.database import init_db
from community_ai_audit.api.routes import (
    audit,
    auth,
    health,
    projects,
    scanners,
    schedules,
    usage,
    webhooks,
)


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, max_reqs: int = 60, window: int = 60):
        super().__init__(app)
        self.max_reqs = max_reqs
        self.window = window
        self.requests: dict[str, list[float]] = defaultdict(list)

    async def dispatch(self, request: Request, call_next):
        client = request.client.host if request.client else "unknown"
        now = time.time()
        timestamps = self.requests[client]
        timestamps[:] = [t for t in timestamps if now - t < self.window]
        if len(timestamps) >= self.max_reqs:
            return JSONResponse({"error": "rate limit exceeded"}, status_code=429)
        timestamps.append(now)
        return await call_next(request)


class UsageMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        try:
            from community_ai_audit.api.database import UseageRecord, get_session

            db = get_session()
            db.add(
                UseageRecord(
                    endpoint=request.url.path,
                    method=request.method,
                    status_code=response.status_code,
                )
            )
            db.commit()
            db.close()
        except Exception:
            pass
        return response


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Community AI Audit API", version=__version__, lifespan=lifespan)
app.add_middleware(RateLimitMiddleware, max_reqs=60, window=60)
app.add_middleware(UsageMiddleware)
app.include_router(health.router)
app.include_router(audit.router, prefix="/audit")
app.include_router(scanners.router, prefix="/scanners")
app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(schedules.router)
app.include_router(webhooks.router)
app.include_router(usage.router)
