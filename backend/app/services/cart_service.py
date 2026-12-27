from sqlalchemy import select
from fastapi import HTTPException

from app.models.entities import Cart, CartItem, Dish


def get_or_create_cart(db, user):
    cart = db.scalar(
        select(Cart).where(Cart.user_id == user.id)
    )

    if cart is None:
        cart = Cart(user_id=user.id)
        db.add(cart)
        db.flush()

    return cart


def validate_dish_for_user(dish, user):
    if user.diet == "veg" and dish.veg_type != "veg":
        raise HTTPException(
            status_code=403,
            detail="This dish is not suitable for a vegetarian user"
        )

    if user.diet == "eggetarian" and dish.veg_type == "nonveg":
        raise HTTPException(
            status_code=403,
            detail="Non-vegetarian dishes are not allowed for this user"
        )

    if user.diet == "jain":
        if dish.veg_type != "veg" or not dish.jain_friendly:
            raise HTTPException(
                status_code=403,
                detail="This dish is not suitable for a Jain user"
            )

    user_allergens = {
        allergen.lower() for allergen in (user.allergens or [])
    }

    dish_allergens = {
        allergen.lower() for allergen in (dish.allergens or [])
    }

    matched_allergens = user_allergens.intersection(dish_allergens)

    if matched_allergens:
        raise HTTPException(
            status_code=403,
            detail=f"Dish contains restricted allergens: {', '.join(sorted(matched_allergens))}"
        )


def add_item_to_cart(db, user, dish_id, quantity):
    dish = db.get(Dish, dish_id)

    if dish is None:
        raise HTTPException(
            status_code=404,
            detail="Dish not found"
        )

    validate_dish_for_user(dish, user)

    cart = get_or_create_cart(db, user)

    cart_item = db.scalar(
        select(CartItem).where(
            CartItem.cart_id == cart.id,
            CartItem.dish_id == dish_id
        )
    )

    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(
            cart_id=cart.id,
            dish_id=dish_id,
            quantity=quantity
        )
        db.add(cart_item)

    db.commit()

    return cart


def get_cart_details(db, user):
    cart = db.scalar(
        select(Cart).where(Cart.user_id == user.id)
    )

    if cart is None:
        return {
            "items": [],
            "total_amount": 0
        }

    results = db.execute(
        select(CartItem, Dish)
        .join(Dish, CartItem.dish_id == Dish.id)
        .where(CartItem.cart_id == cart.id)
    ).all()

    items = []
    total_amount = 0

    for cart_item, dish in results:
        subtotal = dish.price * cart_item.quantity

        items.append({
            "dish_id": dish.id,
            "dish_name": dish.name,
            "quantity": cart_item.quantity,
            "unit_price": dish.price,
            "subtotal": subtotal
        })

        total_amount += subtotal

    return {
        "items": items,
        "total_amount": total_amount
    }


def update_cart_item(db, user, dish_id, quantity):
    cart = db.scalar(
        select(Cart).where(Cart.user_id == user.id)
    )

    if cart is None:
        raise HTTPException(status_code=404, detail="Cart not found")

    cart_item = db.scalar(
        select(CartItem).where(
            CartItem.cart_id == cart.id,
            CartItem.dish_id == dish_id
        )
    )

    if cart_item is None:
        raise HTTPException(status_code=404, detail="Cart item not found")

    cart_item.quantity = quantity
    db.commit()

    return get_cart_details(db, user)


def remove_cart_item(db, user, dish_id):
    cart = db.scalar(
        select(Cart).where(Cart.user_id == user.id)
    )

    if cart is None:
        raise HTTPException(status_code=404, detail="Cart not found")

    cart_item = db.scalar(
        select(CartItem).where(
            CartItem.cart_id == cart.id,
            CartItem.dish_id == dish_id
        )
    )

    if cart_item is None:
        raise HTTPException(status_code=404, detail="Cart item not found")

    db.delete(cart_item)
    db.commit()

    return get_cart_details(db, user)