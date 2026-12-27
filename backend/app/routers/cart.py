from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.entities import User
from app.schemas.cart import (
    AddCartItemRequest,
    UpdateCartItemRequest,
    CartResponse
)
from app.security.auth import get_current_user
from app.services.cart_service import (
    add_item_to_cart,
    get_cart_details,
    update_cart_item,
    remove_cart_item
)

router = APIRouter(prefix="/api/cart", tags=["Cart"])


@router.post("/items", response_model=CartResponse)
def add_cart_item(
    request: AddCartItemRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    add_item_to_cart(
        db,
        current_user,
        request.dish_id,
        request.quantity
    )

    return get_cart_details(db, current_user)


@router.get("", response_model=CartResponse)
def view_cart(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_cart_details(db, current_user)


@router.patch("/items/{dish_id}", response_model=CartResponse)
def change_cart_quantity(
    dish_id: str,
    request: UpdateCartItemRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return update_cart_item(
        db,
        current_user,
        dish_id,
        request.quantity
    )


@router.delete("/items/{dish_id}", response_model=CartResponse)
def delete_cart_item(
    dish_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return remove_cart_item(db, current_user, dish_id)