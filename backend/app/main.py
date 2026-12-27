
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.settings import settings
from app.database.base import Base
from app.database.connection import engine
from app import models

from app.routers.restaurants import router as restaurant_router
from app.routers.evaluation import router as evaluation_router
from app.routers.auth import router as auth_router
from app.routers.cart import router as cart_router
from app.routers.orders import router as orders_router
from app.routers.agent import router as agent_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Twiggy Genie API",
    description="AI-powered food ordering platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        origin.strip()
        for origin in settings.frontend_origins.split(",")
        if origin.strip()
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(restaurant_router)
app.include_router(evaluation_router)
app.include_router(auth_router)
app.include_router(cart_router)
app.include_router(orders_router)
app.include_router(agent_router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Twiggy Genie"
    }


@app.get("/")
def root():
    return {
        "message": "Welcome to Twiggy Genie"
    }
