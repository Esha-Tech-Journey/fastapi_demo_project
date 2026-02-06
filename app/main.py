from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import FRONTEND_ORIGIN
from app.db.base import Base
from app.db.init_db import init_db
from app.db.session import engine
from app.routers import products

app = FastAPI()

origins = [origin.strip() for origin in FRONTEND_ORIGIN.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    init_db()

@app.get("/")
def greet():
    return "Hi, welcome to fastapi learning world!"

app.include_router(products.router, prefix="/products", tags=["products"])
