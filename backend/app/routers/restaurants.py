from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, exists
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.entities import Restaurant, Dish
from app.schemas.restaurant import RestaurantResponse, DishResponse

router = APIRouter(prefix="/api/restaurants", tags=["Restaurants"])


@router.get("", response_model=list[RestaurantResponse])
def search_restaurants(
    city: str | None = None,
    cuisine: str | None = None,
    min_rating: float | None = Query(default=None, ge=0, le=5),
    is_open: bool | None = None,
    max_price: float | None = Query(default=None, ge=0),
    veg_only: bool = False,
    db: Session = Depends(get_db)
):
    query = select(Restaurant)

    if city:
        query = query.where(Restaurant.city.ilike(f"%{city}%"))

    if cuisine:
        query = query.where(Restaurant.cuisine.ilike(f"%{cuisine}%"))

    if min_rating is not None:
        query = query.where(Restaurant.rating >= min_rating)

    if is_open is not None:
        query = query.where(Restaurant.is_open == is_open)

    if max_price is not None or veg_only:
        dish_conditions = [Dish.restaurant_id == Restaurant.id]

        if max_price is not None:
            dish_conditions.append(Dish.price <= max_price)

        if veg_only:
            dish_conditions.append(Dish.veg_type == "veg")

        matching_dish = exists(
            select(Dish.id).where(*dish_conditions)
        )

        query = query.where(matching_dish)

    query = query.order_by(Restaurant.rating.desc())

    return db.scalars(query).all()


@router.get("/{restaurant_id}/menu", response_model=list[DishResponse])
def get_restaurant_menu(
    restaurant_id: str,
    db: Session = Depends(get_db)
):
    restaurant = db.get(Restaurant, restaurant_id)

    if restaurant is None:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    query = select(Dish).where(
        Dish.restaurant_id == restaurant_id
    ).order_by(Dish.rating.desc())

    return db.scalars(query).all()