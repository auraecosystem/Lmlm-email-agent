import httpx
from app.config import get_settings

class LMLMClient:
    def __init__(self):
        self.settings = get_settings()

    async def complete(self, system: str, prompt: str) -> str:
        headers = {"Authorization": f"Bearer {self.settings.lmlm_api_key}"} if self.settings.lmlm_api_key else {}
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                f"{self.settings.lmlm_base_url.rstrip('/')}/chat/completions",
                headers=headers,
                json={"model": self.settings.lmlm_model, "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt}
                ], "temperature": 0.2},
            )
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]
