from abc import ABC, abstractmethod
import httpx
from app.api.models import ChatCompletionRequest, ChatCompletionResponse

class BaseProvider(ABC):
    @abstractmethod
    async def chat_completion(self, request: ChatCompletionRequest) -> ChatCompletionResponse:
        pass

class OpenAIProvider(BaseProvider):
    def __init__(self, base_url: str, api_key: str):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.client = httpx.AsyncClient(timeout=60.0)

    async def chat_completion(self, request: ChatCompletionRequest) -> ChatCompletionResponse:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        response = await self.client.post(
            f"{self.base_url}/chat/completions",
            json=request.model_dump(exclude_none=True),
            headers=headers
        )
        response.raise_for_status()
        return ChatCompletionResponse(**response.json())

    async def close(self):
        await self.client.aclose()
