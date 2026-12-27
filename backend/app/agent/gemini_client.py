from google import genai

from app.config.settings import settings


client = genai.Client(
    api_key=settings.gemini_api_key
)


def generate_response(contents, tools=None):
    config = {
        "temperature": 0.2
    }

    if tools:
        config["tools"] = tools

    response = client.models.generate_content(
        model=settings.gemini_model,
        contents=contents,
        config=config
    )

    return response