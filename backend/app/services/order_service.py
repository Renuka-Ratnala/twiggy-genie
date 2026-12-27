import hashlib
import json
import uuid

from datetime import datetime, timedelta, timezone

from fastapi import HTTPException
from sqlalchemy import select

from app.models.entities import (
    Cart,
    CartItem,
    Dish,
    Restaurant,
    Order,
    OrderItem,
    OrderConfirmation
)


def get_cart_and_items(db, user):
    cart = db.scalar(
        select(Cart).where(Cart.user_id == user.id)
    )

    if cart is None:
        raise HTTPException(status_code=400, detail="Your cart is empty")

    results = db.execute(
        select(CartItem, Dish, Restaurant)
        .join(Dish, CartItem.dish_id == Dish.id)
        .join(Restaurant, Dish.restaurant_id == Restaurant.id)
        .where(CartItem.cart_id == cart.id)
    ).all()

    if not results:
        raise HTTPException(status_code=400, detail="Your cart is empty")

    return cart, results


def calculate_cart_hash(results):
    cart_data = [
        {
            "dish_id": item.dish_id,
            "quantity": item.quantity,
            "price": dish.price
        }
        for item, dish, restaurant in results
    ]

    cart_data.sort(key=lambda item: item["dish_id"])

    encoded = json.dumps(cart_data, sort_keys=True).encode("utf-8")

    return hashlib.sha256(encoded).hexdigest()


def preview_order(db, user):
    cart, results = get_cart_and_items(db, user)

    total_amount = sum(
        dish.price * item.quantity
        for item, dish, restaurant in results
    )

    confirmation_id = str(uuid.uuid4())

    confirmation = OrderConfirmation(
        id=confirmation_id,
        user_id=user.id,
        cart_id=cart.id,
        cart_hash=calculate_cart_hash(results),
        expires_at=datetime.now(timezone.utc) + timedelta(minutes=10)
    )

    db.add(confirmation)
    db.commit()

    items = [
        {
            "dish_id": dish.id,
            "dish_name": dish.name,
            "quantity": item.quantity,
            "unit_price": dish.price,
            "subtotal": dish.price * item.quantity
        }
        for item, dish, restaurant in results
    ]

    return {
        "confirmation_id": confirmation_id,
        "items": items,
        "total_amount": total_amount,
        "expires_in_seconds": 600,
        "requires_additional_confirmation": total_amount > 2000
    }


def place_order(db, user, confirmation_id, high_value_confirmed):
    confirmation = db.get(OrderConfirmation, confirmation_id)

    if confirmation is None or confirmation.user_id != user.id:
        raise HTTPException(
            status_code=400,
            detail="Invalid order confirmation"
        )

    now = datetime.now(timezone.utc)
    expires_at = confirmation.expires_at

    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    if confirmation.used_at is not None:
        raise HTTPException(
            status_code=400,
            detail="This confirmation has already been used"
        )

    if expires_at <= now:
        raise HTTPException(
            status_code=400,
            detail="Order confirmation has expired. Preview your cart again."
        )

    cart, results = get_cart_and_items(db, user)

    if cart.id != confirmation.cart_id:
        raise HTTPException(
            status_code=400,
            detail="Cart has changed. Preview your cart again."
        )

    current_hash = calculate_cart_hash(results)

    if current_hash != confirmation.cart_hash:
        raise HTTPException(
            status_code=400,
            detail="Cart has changed. Preview your cart again."
        )

    total_amount = sum(
        dish.price * item.quantity
        for item, dish, restaurant in results
    )

    if total_amount > 2000 and not high_value_confirmed:
        raise HTTPException(
            status_code=400,
            detail="This order exceeds ₹2000. Explicit additional confirmation is required."
        )

    closed_restaurants = [
        restaurant.name
        for item, dish, restaurant in results
        if not restaurant.is_open
    ]

    if closed_restaurants:
        raise HTTPException(
            status_code=400,
            detail=f"These restaurants are closed: {', '.join(closed_restaurants)}"
        )

    order = Order(
        id=str(uuid.uuid4()),
        user_id=user.id,
        total_amount=total_amount,
        status="PLACED"
    )

    db.add(order)
    db.flush()

    for item, dish, restaurant in results:
        order_item = OrderItem(
            order_id=order.id,
            dish_id=dish.id,
            dish_name=dish.name,
            quantity=item.quantity,
            unit_price=dish.price
        )
        db.add(order_item)

    confirmation.used_at = now

    for item, dish, restaurant in results:
        db.delete(item)

    db.commit()
    db.refresh(order)

    return {
        "id": order.id,
        "total_amount": order.total_amount,
        "status": order.status
    }

def get_order_status(db, user, order_id):
    order = db.scalar(
        select(Order).where(
            Order.id == order_id,
            Order.user_id == user.id
        )
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return {
        "id": order.id,
        "status": order.status,
        "total_amount": order.total_amount
    }


def cancel_order(db, user, order_id):
    order = db.scalar(
        select(Order).where(
            Order.id == order_id,
            Order.user_id == user.id
        )
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    if order.status not in ["PLACED", "ACCEPTED", "PREPARING"]:
        raise HTTPException(
            status_code=400,
            detail="This order can no longer be cancelled"
        )

    order.status = "CANCELLED"
    db.commit()
    db.refresh(order)

    return {
        "id": order.id,
        "status": order.status,
        "total_amount": order.total_amount
    }


def simulate_order_status(db, user, order_id):
    order = db.scalar(
        select(Order).where(
            Order.id == order_id,
            Order.user_id == user.id
        )
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    statuses = [
        "PLACED",
        "ACCEPTED",
        "PREPARING",
        "OUT_FOR_DELIVERY",
        "DELIVERED"
    ]

    if order.status not in statuses:
        raise HTTPException(
            status_code=400,
            detail="Cannot advance this order status"
        )

    current_index = statuses.index(order.status)

    if current_index == len(statuses) - 1:
        raise HTTPException(
            status_code=400,
            detail="Order is already delivered"
        )

    order.status = statuses[current_index + 1]

    db.commit()
    db.refresh(order)

    return {
        "id": order.id,
        "status": order.status,
        "total_amount": order.total_amount
    }