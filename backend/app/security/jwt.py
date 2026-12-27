
from datetime import datetime, timedelta, timezone

from jose import jwt

from app.config.settings import settings


MCP_RESOURCE_URL = "http://127.0.0.1:8001/mcp"


def create_access_token(user_id: int):
    expires_at = datetime.now(timezone.utc) + timedelta(
        minutes=settings.access_token_expire_minutes
    )

    payload = {
        "sub": str(user_id),
        "exp": expires_at,
        "aud": MCP_RESOURCE_URL
    }

    return jwt.encode(
        payload,
        settings.jwt_secret,
        algorithm=settings.jwt_algorithm
    )