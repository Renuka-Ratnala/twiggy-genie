
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    jwt_secret: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    gemini_api_key: str
    gemini_model: str = "gemini-3.5-flash-lite"
    mcp_resource_url: str = "http://127.0.0.1:8001/mcp"
    mcp_server_url: str = "http://127.0.0.1:8001/mcp"
    mcp_issuer_url: str = "http://127.0.0.1:8000"
    frontend_origins: str = "http://localhost:5173,http://127.0.0.1:5173"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
