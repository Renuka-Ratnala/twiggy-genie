
from typing import Literal

from pydantic import BaseModel, Field


class EvaluationProfile(BaseModel):
    diet: Literal["veg", "jain", "eggetarian", "nonveg"]
    allergens: list[str] = Field(default_factory=list)
    city: str
    budget: float = Field(default=500, ge=0)


class RegisterRequest(BaseModel):
    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=8, max_length=72)
    city: str = Field(min_length=2, max_length=100)
    diet: Literal["veg", "jain", "eggetarian", "nonveg"] = "veg"
    allergens: list[str] = Field(default_factory=list)
    default_budget: int = Field(default=500, ge=0)


class LoginRequest(BaseModel):
    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=8, max_length=72)


class TokenResponse(BaseModel):
    token: str


class UserProfileResponse(BaseModel):
    id: int
    email: str
    diet: str
    allergens: list[str]
    city: str
    default_budget: float
