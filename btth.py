from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class ProductCreate(BaseModel):
    id: int
    name: str = Field(..., min_length=1, description="Tên sản phẩm không được rỗng")
    price: float = Field(..., gt=0, description="Giá sản phẩm phải lớn hơn 0")
    
@app.post("/products")
def create_product(product: ProductCreate):
    next_id = max(p["id"] for p in products) + 1 if products else 1
    new_product = {
        "id": next_id,
        "name": product.name,
        "price": product.price
    }
    products.append(new_product)
    return new_product


@app.get("/products")
def get_products():
    return products


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(index)
            return {"message": f"Đã xóa sản phẩm {product_id} thành công"}
    raise HTTPException(status_code=404, detail="Product not found")