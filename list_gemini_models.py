import httpx

from app.core.config import settings

response = httpx.get(
    f"{settings.GEMINI_BASE_URL}/models",
    headers={"x-goog-api-key": settings.GEMINI_API_KEY},
    params={"pageSize": 200},
    timeout=30,
)
response.raise_for_status()
for model in response.json().get("models", []):
    print(model["name"].removeprefix("models/"), model.get("supportedGenerationMethods", ""))