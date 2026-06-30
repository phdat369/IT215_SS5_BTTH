from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()
products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]
class Product(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
@app.get("/products")
def get_products():
    return {
        "message": "List products",
        "data": products
    }
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: Product):
    new_id = max((p["id"] for p in products), default=0) + 1
    new_product = {
        "id": new_id,
        **product.dict()
    }
    products.append(new_product)
    return {
        "message": "Create successful",
        "data": new_product
    }
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )
    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    products.remove(product)
    return {
        "message": "Delete successful"
    }