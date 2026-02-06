from app.db.session import SessionLocal
from app.models.product import Product as ProductModel

seed_products = [
    {"id": 1, "name": "phone", "description": "budget phone", "price": 99, "quantity": 10},
    {"id": 2, "name": "laptop", "description": "gaming laptop", "price": 999, "quantity": 6},
    {"id": 3, "name": "tablet", "description": "10-inch tablet", "price": 349, "quantity": 8},
    {"id": 4, "name": "headphones", "description": "wireless over-ear", "price": 149, "quantity": 25},
    {"id": 5, "name": "monitor", "description": "27 inch 144Hz", "price": 299, "quantity": 12},
    {"id": 6, "name": "keyboard", "description": "mechanical keyboard", "price": 89, "quantity": 30},
    {"id": 7, "name": "mouse", "description": "ergonomic mouse", "price": 59, "quantity": 40},
    {"id": 8, "name": "smartwatch", "description": "fitness smartwatch", "price": 199, "quantity": 15},
    {"id": 9, "name": "camera", "description": "mirrorless camera", "price": 799, "quantity": 5},
    {"id": 10, "name": "speaker", "description": "bluetooth speaker", "price": 129, "quantity": 20},
]

def init_db() -> None:
    db = SessionLocal()
    try:
        count = db.query(ProductModel).count()
        if count == 0:
            for product in seed_products:
                db.add(ProductModel(**product))
            db.commit()
    finally:
        db.close()
