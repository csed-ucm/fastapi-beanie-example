from fastapi import APIRouter

router = APIRouter()

from typing import Optional, List
from fastapi import HTTPException, Depends
from app.models import Product as ProductModel
from app.actions import get_product, create_product, delete_product, update_product
from app.dependencies import get_product_with_id

# CHALLENGE:
# Remove any working CRUD implementations.
# Your task is to implement the following API endpoints using the Pydantic schemas,
# Beanie documents, and actions that you will build:
#
# - GET /products/      -> Retrieve all products.
# - GET /products/{id}  -> Retrieve a product by ID.
# - POST /products/     -> Create a new product.
# - PATCH /products/{id} -> Update an existing product.
# - DELETE /products/{id} -> Delete a product.
#
# For each endpoint:
# - Validate the incoming data using your custom Pydantic schemas.
# - Delegate business logic to functions in the actions module.
# - Return appropriate responses and status codes.
#
# Example (for guidance):
#
# @router.post("/", response_model=YourCreateProductResponseSchema, status_code=201)
# async def create_product_endpoint(product: YourCreateProductRequestSchema):
#     # TODO: Implement creation logic using your actions function
#     pass

# get all products
@router.get("/", response_model=List[ProductModel], status_code=200)
async def get_products_endpoint():

    try:
        products = await get_product()
        return products
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = str(e)
    )

# get a product by ID
# @router.get("/{id}", response_model=ProductModel, status_code=200)
# async def get_product_endpoint(product_id: str):

#     try:
#         products = await get_product(product_id)
#         return products
#     except Exception as e:
#         raise HTTPException(
#         status_code = 500,
#         detail = str(e)
#     )

@router.get("/{id}", response_model=ProductModel, status_code=200)
async def get_product_endpoint(product: ProductModel = Depends(get_product_with_id)):
    return product

# add a product
@router.post("/", response_model=ProductModel, status_code=200)
async def add_product_endpoint(product: ProductModel):
    try:
        product = await create_product(product)
        return product
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = str(e)
    )

# delete a product
@router.delete("/{id}", response_model=ProductModel, status_code=200)
async def delete_product_endpoint(product_id: str):
    try:
        product = await delete_product(product_id)
        return product
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = str(e)
    )

# update a product
@router.put("/{id}", response_model=ProductModel, status_code=200)
async def update_product_endpoint(new_product: ProductModel):
    try:
        product = await update_product(new_product.product_id, new_product)
        return product
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = str(e)
    )



# {
#   "name": "Vegan Vanilla Protein Powder",
#   "description": "A high-quality vegan protein supplement made from pea and rice protein.",
#   "category": {
#     "name": "Supplements",
#     "description": "Health and wellness supplements for fitness and general well-being."
#   },
#   "price": 29.99,
#   "color": "Red",
#   "weight": 530,
# }