
import json
from pathlib import Path

from sqlalchemy import select, func

from app.database.connection import SessionLocal
from app.models.entities import Restaurant, Dish


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATASET_DIR = PROJECT_ROOT / "dataset"


def load_json(filename):
    file_path = DATASET_DIR / filename

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def seed_restaurants(db):
    restaurants = load_json("restaurants.json")

    for item in restaurants:
        db.merge(Restaurant(**item))

    db.flush()
    print(f"Processed {len(restaurants)} restaurants")


def seed_dishes(db):
    dishes = load_json("dishes.json")

    for item in dishes:
        db.merge(Dish(**item))

    db.flush()
    print(f"Processed {len(dishes)} dishes")


def verify_data(db):
    restaurant_count = db.scalar(
        select(func.count()).select_from(Restaurant)
    )

    dish_count = db.scalar(
        select(func.count()).select_from(Dish)
    )

    print("\nDatabase verification")
    print("---------------------")
    print(f"Restaurants: {restaurant_count}")
    print(f"Dishes: {dish_count}")

    if restaurant_count != 120 or dish_count != 3000:
        raise RuntimeError("Dataset record count verification failed")

    print("Dataset imported and verified successfully!")


def main():
    db = SessionLocal()

    try:
        seed_restaurants(db)
        seed_dishes(db)
        db.commit()
        verify_data(db)

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()
