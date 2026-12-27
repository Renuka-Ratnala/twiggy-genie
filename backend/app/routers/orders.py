
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.entities import User
from app.schemas.order import (
    OrderPreviewResponse,
    PlaceOrderRequest,
    OrderResponse,
    OrderTrackingResponse
)
from app.security.auth import get_current_user
from app.services.order_service import (
    preview_order,
    place_order,
    get_order_status,
    cancel_order,
    simulate_order_status
)

router = APIRouter(prefix="/api/orders", tags=["Orders"])


@router.post("/preview", response_model=OrderPreviewResponse)
def create_order_preview(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return preview_order(db, current_user)


@router.post("/place", response_model=OrderResponse)
def create_order(
    request: PlaceOrderRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return place_order(
        db,
        current_user,
        request.confirmation_id,
        request.high_value_confirmed
    )


@router.get("/{order_id}/track", response_model=OrderTrackingResponse)
def track_order(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_order_status(db, current_user, order_id)


@router.post("/{order_id}/cancel", response_model=OrderTrackingResponse)
def cancel_existing_order(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return cancel_order(db, current_user, order_id)


@router.post("/{order_id}/simulate-status", response_model=OrderTrackingResponse)
def advance_order_status(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return simulate_order_status(db, current_user, order_id)
