
from jose import jwt, JWTError

from mcp.server.auth.provider import AccessToken, TokenVerifier

from app.config.settings import settings
from app.database.connection import SessionLocal
from app.models.entities import User


class TwiggyTokenVerifier(TokenVerifier):

    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            payload = jwt.decode(
                token,
                settings.jwt_secret,
                algorithms=[settings.jwt_algorithm],
                audience="http://127.0.0.1:8001/mcp"
            )

            user_id = int(payload.get("sub"))
            expires_at = int(payload.get("exp"))

            with SessionLocal() as db:
                user = db.get(User, user_id)

                if user is None:
                    return None

            return AccessToken(
                token=token,
                client_id="twiggy-genie-client",
                scopes=["twiggy:access"],
                expires_at=expires_at,
                subject=str(user_id),
                claims=payload
            )

        except (JWTError, ValueError, TypeError, KeyError):
            return None