
import os

from pydantic import AnyHttpUrl
from sqlalchemy import select

from mcp.server import MCPServer
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.settings import AuthSettings

from app.config.settings import settings
from app.database.connection import SessionLocal
from app.models.entities import User, Restaurant, Dish
from app.mcp_server.auth import TwiggyTokenVerifier

from app.services.cart_service import (
    add_item_to_cart,
    get_cart_details
)

from app.services.order_service import (
    preview_order as create_order_preview,
    place_order as create_order,
    get_order_status,
    cancel_order as cancel_existing_order
)


RESOURCE_URL = settings.mcp_resource_url

mcp = MCPServer(
    "Twiggy Genie",
    token_verifier=TwiggyTokenVerifier(),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl(settings.mcp_issuer_url),
        resource_server_url=AnyHttpUrl(RESOURCE_URL),
        required_scopes=["twiggy:access"],
        validate_token_resource=False
    )
)


def get_authenticated_user(db):
    access_token = get_access_token()

    if access_token is None or not access_token.subject:
        raise PermissionError("Authentication required")

    user = db.get(User, int(access_token.subject))

    if user is None:
        raise PermissionError("Authenticated user not found")

    return user


def is_dish_allowed(dish, user):
    if user.diet == "veg" and dish.veg_type != "veg":
        return False

    if user.diet == "eggetarian" and dish.veg_type == "nonveg":
        return False

    if user.diet == "jain":
        if dish.veg_type != "veg" or not dish.jain_friendly:
            return False

    user_allergens = {
        item.lower() for item in (user.allergens or [])
    }

    dish_allergens = {
        item.lower() for item in (dish.allergens or [])
    }

    if user_allergens.intersection(dish_allergens):
        return False

    return True


@mcp.tool()
def search_restaurants(
    city: str = "",
    cuisine: str = "",
    min_rating: float = 0,
    max_price: float = 0,
    restaurant_name: str = ""
) -> list[dict]:
    """Search restaurants by name, city, cuisine, rating and dish price while respecting dietary and allergen restrictions."""

    with SessionLocal() as db:
        user = get_authenticated_user(db)

        query = select(Restaurant)

        search_city = city or user.city

        if search_city:
            query = query.where(
                Restaurant.city.ilike(f"%{search_city}%")
            )

        if restaurant_name:
            query = query.where(
                Restaurant.name.ilike(f"%{restaurant_name.strip()}%")
            )

        if cuisine:
            query = query.where(
                Restaurant.cuisine.ilike(f"%{cuisine}%")
            )

        if min_rating:
            query = query.where(
                Restaurant.rating >= min_rating
            )

        query = query.where(Restaurant.is_open.is_(True))

        restaurants = db.scalars(
            query.order_by(Restaurant.rating.desc())
        ).all()

        results = []

        for restaurant in restaurants:
            dish_query = select(Dish).where(
                Dish.restaurant_id == restaurant.id
            )

            if max_price > 0:
                dish_query = dish_query.where(
                    Dish.price <= max_price
                )

            dishes = db.scalars(dish_query).all()

            allowed_dishes = [
                dish for dish in dishes
                if is_dish_allowed(dish, user)
            ]

            if allowed_dishes:
                results.append({
                    "id": restaurant.id,
                    "name": restaurant.name,
                    "city": restaurant.city,
                    "cuisine": restaurant.cuisine,
                    "rating": restaurant.rating,
                    "price_band": restaurant.price_band,
                    "open_hours": restaurant.open_hours,
                    "available_dishes": len(allowed_dishes),
                    "description": restaurant.description
                })

        return results[:20]


@mcp.tool()
def add_to_cart(
    dish_id: str,
    quantity: int = 1
) -> dict:
    """Add a dish to the authenticated user's cart after checking dietary and allergen restrictions."""

    if quantity < 1 or quantity > 20:
        return {"error": "Quantity must be between 1 and 20"}

    with SessionLocal() as db:
        user = get_authenticated_user(db)

        dish = db.get(Dish, dish_id)

        if dish is None:
            return {"error": "Dish not found"}

        restaurant = db.get(Restaurant, dish.restaurant_id)

        if restaurant is None or not restaurant.is_open:
            return {"error": "Restaurant is closed or unavailable"}

        if not is_dish_allowed(dish, user):
            return {
                "error": "Dish violates dietary or allergen restrictions"
            }

        add_item_to_cart(db, user, dish_id, quantity)

        return get_cart_details(db, user)


@mcp.tool()
def view_cart() -> dict:
    """View the authenticated user's current shopping cart."""

    with SessionLocal() as db:
        user = get_authenticated_user(db)

        return get_cart_details(db, user)


@mcp.tool()
def preview_order() -> dict:
    """Preview the authenticated user's cart and generate a temporary confirmation ID."""

    with SessionLocal() as db:
        user = get_authenticated_user(db)
        return create_order_preview(db, user)


@mcp.tool()
def place_order(
    confirmation_id: str,
    high_value_confirmed: bool = False
) -> dict:
    """Place an order using a valid, unexpired, unused confirmation ID."""

    with SessionLocal() as db:
        user = get_authenticated_user(db)

        return create_order(
            db,
            user,
            confirmation_id,
            high_value_confirmed
        )


@mcp.tool()
def cancel_order(order_id: str) -> dict:
    """Cancel an eligible order belonging to the authenticated user."""

    with SessionLocal() as db:
        user = get_authenticated_user(db)
        return cancel_existing_order(db, user, order_id)


@mcp.tool()
def track_order(order_id: str) -> dict:
    """Track the status of an order belonging to the authenticated user."""

    with SessionLocal() as db:
        user = get_authenticated_user(db)
        return get_order_status(db, user, order_id)


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8001"))
    )
