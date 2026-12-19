from fastapi import FastAPI, HTTPException
from app.api.models import ChatCompletionRequest, ChatCompletionResponse
from app.providers.base import OpenAIProvider
from app.core.config import get_settings
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    # Initialize provider
    app.state.provider = OpenAIProvider(
        base_url=settings.llm_base_url,
        api_key=settings.llm_api_key
    )
    yield
    # Cleanup
    await app.state.provider.close()

app = FastAPI(title="GatewayAI", lifespan=lifespan)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/v1/chat/completions", response_model=ChatCompletionResponse)
async def chat_completions(request: ChatCompletionRequest):
    try:
        response = await app.state.provider.chat_completion(request)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
