from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


class Product(BaseModel):
    id: int
    label: str

# Temporary data
products = []

# READ - All products
@router.get("/")
def get_products():
    return products;

# READ - One product
@router.get("/{product_id}")
def get_product(product_id: int):
   for product in products:
        if product.id == product_id:
            return product
        return {"message": "Product not found"}

# CREATE
@router.post("/")
def create_product(product: Product):
    products.append(product)
    return {
        "message": "Product created",
        "product": product
    }

# UPDATE
@router.put("/{product_id}")
def update_product(product_id: int, updated_product: Product):

    for index, product in enumerate(products):

        if product.id == product_id:
            products[index] = updated_product

            return {
                "message": "Product updated",
                "product": updated_product
            }

    return {"message": "Product not found"}


# DELETE
@router.delete("/{product_id}")
def delete_product(product_id: int):

    for index, product in enumerate(products):

        if product.id == product_id:
            deleted_product = products.pop(index)

            return {
                "message": "Product deleted",
                "product": deleted_product
            }

    return {"message": "Product not found"}

