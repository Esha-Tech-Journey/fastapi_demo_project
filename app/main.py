from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from mangum import Mangum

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
    return {"message": "CI/CD with Lambda Working!"}

app.include_router(products.router, prefix="/products", tags=["products"])

# This is REQUIRED for Lambda
handler = Mangum(app)

# Optional: local development entrypoint (Lambda does not use this)
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
