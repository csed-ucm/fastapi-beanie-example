from fastapi import APIRouter, Depends, HTTPException, status

router = APIRouter()

@router.get("/", response_model=Schemas.GetAllProductsResponse)
async def get_all_products():
    products = await Actions.get_all_products()
    return {"products": products}


@router.get("/{product_id}", response_model=Schemas.GetProductResponse)
async def get_product(product: Documents.Product = Depends(product_dependency)):
    return await Actions.get_product(product)


@router.post("/", response_model=Schemas.CreateProductResponse, status_code=201)
async def create_product(product: Schemas.CreateProductRequest):
    new_product = await Actions.create_product(**product.model_dump())
    return new_product


@router.patch("/{product_id}", response_model=Schemas.UpdateProductResponse)
async def update_product(
    request_body: Schemas.UpdateProductRequest,
    product: Documents.Product = Depends(product_dependency),
):
    updated = await Actions.update_product(product, **request_body.model_dump())
    return updated


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product: Documents.Product = Depends(product_dependency)):
    await Actions.delete_product(product)
    # Return nothing on purpose for 204


try:
    ...
except APIException as e:
    raise HTTPException(status_code=e.code, detail=e.detail)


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
