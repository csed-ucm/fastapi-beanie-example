from fastapi import APIRouter, HTTPException, Depends
# from typing import Optional

from app.models import Product as ProductModel
from app.actions import create_product, delete_product, update_product, get_all_products
from app.dependencies import get_product_with_id

from app.schemas import GetAllProductsRes
from app.schemas import GetAProductRes
from app.schemas import CreateProductReq
from app.schemas import CreateProductRes
from app.schemas import UpdateProductReq

router = APIRouter()

# get all products
@router.get("/", response_model=GetAllProductsRes, status_code=200)
async def get_products_endpoint() -> dict[str, list[ProductModel]]:

    try:
        products = await get_all_products()
        return {"products": products}
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = str(e)
    )


# get a product by ID
@router.get("/{id}", response_model=GetAProductRes, status_code=200)
async def get_product_endpoint(product: GetAProductRes = Depends(get_product_with_id)) -> ProductModel:
    return product


# add a product
@router.post("/", response_model=CreateProductRes, status_code=201)
async def add_product_endpoint(product: CreateProductReq) -> ProductModel:

    try:
        product = await create_product(product)
        return product
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = str(e)
    )


# delete a product
@router.delete("/{id}", status_code=204)
async def delete_product_endpoint(id: str) -> None:

    try:
        await delete_product(id)
        return None
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

# update a product
@router.patch("/{id}", response_model=CreateProductRes, status_code=200)
async def update_product_endpoint(id: str, update_data: UpdateProductReq) -> ProductModel:

    try:
        product = await update_product(
            id,
            update_data.name,
            update_data.category,
            update_data.description,
            update_data.price,
        )
        return product
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# {
#   "name": "Vegan Vanilla Protein Powder",
#   "description": "A high-quality vegan protein supplement made from pea and rice protein.",
#   "category": {
#     "name": "Supplements",
#     "description": "Health and wellness supplements for fitness and general well-being."
#   },
#   "price": 29.99,
#   "color": "Red",
#   "weight": 530
# 