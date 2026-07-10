from fastapi import FastAPI

from app.database import engine
from app.models.product import Product
from app.routers.product import router

Product.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Product API is running"}
