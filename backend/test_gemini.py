from google import genai

from app.config.settings import settings


client = genai.Client(api_key=settings.gemini_api_key)

response = client.models.generate_content(
    model=settings.gemini_model,
    contents="Reply with exactly: Twiggy Genie is ready."
)

print(response.text)