import os

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import SessionLocal, engine
import database_models
from sqlalchemy.orm import Session

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

app = FastAPI()

raw_origins = os.getenv("FRONTEND_ORIGIN", "http://localhost:3000")
origins = [origin.strip() for origin in raw_origins.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "Hi, welcome to fastapi learning world!"

Product_list = [
    Product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    Product(id=2, name="laptop", description="gaming laptop", price=999, quantity=6),
    Product(id=3, name="tablet", description="10-inch tablet", price=349, quantity=8),
    Product(id=4, name="headphones", description="wireless over-ear", price=149, quantity=25),
    Product(id=5, name="monitor", description="27 inch 144Hz", price=299, quantity=12),
    Product(id=6, name="keyboard", description="mechanical keyboard", price=89, quantity=30),
    Product(id=7, name="mouse", description="ergonomic mouse", price=59, quantity=40),
    Product(id=8, name="smartwatch", description="fitness smartwatch", price=199, quantity=15),
    Product(id=9, name="camera", description="mirrorless camera", price=799, quantity=5),
    Product(id=10, name="speaker", description="bluetooth speaker", price=129, quantity=20),
]
# good practice for creating databse
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
 
#not good practice
def init_db():
    db= SessionLocal()
    count = db.query(database_models.Product).count()
    if count == 0:
        for product in Product_list:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
init_db()

#to get all product details
@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

#to get a siingle product details
@app.get("/products/{id}")
def get_single_product(id:int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        return db_product
    
    return "product not found"

#to add new product 
@app.post("/products")
def add_product(new_Product : Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**new_Product.model_dump()))
    db.commit()
    return new_Product

#to update the product from products list
@app.put("/products/{id}")
def update_product(id: int, updated_product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name = updated_product.name
        db_product.price = updated_product.price
        db_product.description = updated_product.description
        db_product.quantity = updated_product.quantity
        db.commit()
        return "product updated"
    else:
        return "No product found"


    # for i in range(len(Product_list)):
    #     if Product_list[i].id == id:
    #         Product_list[i] = updated_product
    #         return "Product updated Successfully"
    
    

#to delete the product detailes
@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else:
        return "No Product Found"


    
    
    # for i in range(len(Product_list)):
    #     if Product_list[i].id == id:
    #         #Product_list.remove(del_product)
    #         del Product_list[i]
    #         return "Product deleted successfully!"
        
    # return "No Product Found"  