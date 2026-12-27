
import traceback

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field

from app.models.entities import User
from app.security.auth import get_current_user
from app.agent.service import chat_with_agent


router = APIRouter(
    prefix="/api/agent",
    tags=["AI Agent"]
)

security = HTTPBearer()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    reply: str
    tool_trace: list[dict]


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    current_user: User = Depends(get_current_user)
):
    try:
        return await chat_with_agent(
            token=credentials.credentials,
            message=request.message
        )

    except Exception:
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail="Unable to process your request"
        )
