import hashlib
import secrets
import uuid

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.entities import User
from app.schemas.auth import EvaluationProfile, TokenResponse
from app.security.jwt import create_access_token

router = APIRouter(prefix="/api/eval", tags=["Evaluation"])


@router.post("/token", response_model=TokenResponse)
def create_evaluation_token(
    profile: EvaluationProfile,
    db: Session = Depends(get_db)
):
    random_secret = secrets.token_bytes(32)
    password_hash = hashlib.sha256(random_secret).hexdigest()

    user = User(
        email=f"eval-{uuid.uuid4()}@twiggy.local",
        password_hash=password_hash,
        diet=profile.diet,
        allergens=profile.allergens,
        city=profile.city,
        default_budget=profile.budget
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token(user.id)

    return {"token": token}