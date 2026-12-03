import asyncio
import os
import secrets

from fastapi import FastAPI, Depends, Header, HTTPException
from pydantic import BaseModel, Field
from ai_project_skeleton.policy_rag import answer, answer_stream

from fastapi import Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse, StreamingResponse

REQUEST_TIMEOUT_SECONDS = 30
def get_user_key(request: Request):
    return request.headers.get("X-API-Key") or request.client.host


limiter = Limiter(key_func=get_user_key)

app = FastAPI(
    title="Policy RAG API",
    description="FastAPI service for HR and IT Policy Assistant",
    version="1.0.0"
)

app.state.limiter = limiter

async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"detail": "Rate limit exceeded. Try again later."},
        headers={"Retry-After": "60"}
    )
app.add_exception_handler(
    RateLimitExceeded,
    rate_limit_handler
)

def verify_api_key(x_api_key: str = Header(default=None)):
    api_key = os.getenv("API_ACCESS_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="API key is not configured"
        )

    if not x_api_key or not secrets.compare_digest(x_api_key, api_key):
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )


class AskRequest(BaseModel):
    question: str = Field(min_length=2, max_length=500)


class AskResponse(BaseModel):
    question: str
    answer: str


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "Policy RAG API"
    }


@app.post(
    "/ask",
    response_model=AskResponse,
    dependencies=[Depends(verify_api_key)]
)
@limiter.limit("10/minute")
async def ask(request: Request, body: AskRequest):

    try:
        result = await asyncio.wait_for(
            asyncio.to_thread(answer, body.question),
            timeout=REQUEST_TIMEOUT_SECONDS
    )

    except asyncio.TimeoutError:
        raise HTTPException(
        status_code=504,
        detail="Request timed out. Please try again."
    )

    return {
        "question": body.question,
        "answer": result
    }
@app.post(
    "/ask/stream",
    dependencies=[Depends(verify_api_key)]
)
@limiter.limit("10/minute")
async def ask_stream(request: Request, body: AskRequest):

    return StreamingResponse(
        answer_stream(body.question),
        media_type="text/plain"
    )
