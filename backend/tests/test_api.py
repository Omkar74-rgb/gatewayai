import pytest
from httpx import AsyncClient, ASGITransport
import respx
from httpx import Response
from asgi_lifespan import LifespanManager
from app.core.config import get_settings
from app.main import app


@pytest.mark.asyncio
async def test_health():
    async with LifespanManager(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
            response = await ac.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
@respx.mock
async def test_chat_completions_proxy(monkeypatch):
    test_base_url = "http://test-upstream/v1"
    test_api_key = "test-key"

    monkeypatch.setenv("LLM_BASE_URL", test_base_url)
    monkeypatch.setenv("LLM_API_KEY", test_api_key)
    monkeypatch.setenv("LLM_MODEL", "test-model")

    # Clear cached settings so get_settings() re-reads from environment
    get_settings.cache_clear()

    # Mock upstream - use the test base URL
    mock_response = {
        "id": "chatcmpl-123",
        "object": "chat.completion",
        "created": 1677652288,
        "model": "test-model",
        "choices": [{
            "message": {
                "role": "assistant",
                "content": "Hello! How can I assist you today?"
            },
            "finish_reason": "stop",
            "index": 0
        }],
        "usage": {
            "prompt_tokens": 9,
            "completion_tokens": 9,
            "total_tokens": 18
        }
    }

    # Intercept the call to the upstream provider using test base URL
    respx.post(f"{test_base_url}/chat/completions").mock(return_value=Response(200, json=mock_response))

    async with LifespanManager(app):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
            request_data = {
                "model": "test-model",
                "messages": [{"role": "user", "content": "Hi"}]
            }
            response = await ac.post("/v1/chat/completions", json=request_data)

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "chatcmpl-123"
    assert data["choices"][0]["message"]["content"] == "Hello! How can I assist you today?"

