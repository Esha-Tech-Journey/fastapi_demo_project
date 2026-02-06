from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.db import get_db
from app.models.product import Product as ProductModel
from app.schemas.product import Product as ProductSchema

router = APIRouter()

@router.get("/")
def get_all_products(db: Session = Depends(get_db)):
    return db.query(ProductModel).all()

@router.get("/{id}")
def get_single_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(ProductModel).filter(ProductModel.id == id).first()
    if db_product:
        return db_product
    return "product not found"

@router.post("/")
def add_product(new_product: ProductSchema, db: Session = Depends(get_db)):
    db.add(ProductModel(**new_product.dict()))
    db.commit()
    return new_product

@router.put("/{id}")
def update_product(id: int, updated_product: ProductSchema, db: Session = Depends(get_db)):
    db_product = db.query(ProductModel).filter(ProductModel.id == id).first()
    if db_product:
        db_product.name = updated_product.name
        db_product.price = updated_product.price
        db_product.description = updated_product.description
        db_product.quantity = updated_product.quantity
        db.commit()
        return "product updated"
    return "No product found"

@router.delete("/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(ProductModel).filter(ProductModel.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    return "No Product Found"
