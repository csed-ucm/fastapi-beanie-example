import typing
from functools import wraps
from typing import Optional, List

from beanie import PydanticObjectId
from pydantic import ValidationError

from app.documents import Product
from app.exceptions import InternalServerError
from app.models import Category


# Wrapper function to run action and rais InternalServerError if it fails
@typing.no_type_check
def run_action(action):
    @wraps(action)
    async def wrapper(*args, **kwargs):
        try:
            # Call the wrapped function with provided arguments.
            return await action(*args, **kwargs)
        except Exception as e:
            # Convert APIException into HTTPException with corresponding code and message.
            raise InternalServerError(str(e))

    return wrapper


@run_action
async def list_products() -> List[Product]:
    return Product.find_all().to_list()


@run_action
async def fetch_product(product_id: PydanticObjectId) -> Optional[Product]:
    product = await Product.get(product_id)
    if product is None:
        raise InternalServerError(f"Product with ID {product_id} not found.")
    return product


@run_action
async def add_product(
    name: str,
    price: float,
    category: Category,
    description: str = "",
    in_stock: bool = True,
) -> Product:
    if price < 0:
        raise InternalServerError("Price must be >= 0")

    try:
        product = Product(
            name=name,
            price=price,
            category=category,
            description=description,
            in_stock=in_stock
        )
        await product.insert()
        return product
    except ValidationError as ve:
        raise InternalServerError(str(ve))
    

@run_action
async def modify_product(
    product_id: PydanticObjectId,
    name: Optional[str] = None,
    price: Optional[float] = None,
    category: Optional[Category] = None,
    description: Optional[str] = None,
    in_stock: Optional[bool] = None,
) -> Product:
    product = await fetch_product(product_id)
    if product is None:
        raise InternalServerError(f"Product with ID {product_id} not found.")

    if name is not None:
        product.name = name
    if price is not None:
        if price < 0:
            raise InternalServerError("Price must be >= 0")
        product.price = price
    if category is not None:
        product.category = category
    if description is not None:
        product.description = description
    if in_stock is not None:
        product.in_stock = in_stock

    await product.save()
    return product


@run_action
async def remove_product(product_id: PydanticObjectId) -> bool:
    product = await Product.get(product_id)
    if product is None:
        return False

    await product.delete()
    return True


# CHALLENGE:
# Remove the existing CRUD business logic.
# Your task is to implement the action functions that will perform the following:
#
# - Create a new product:
#     * Validate inputs.
#     * Insert the new product into the MongoDB collection using Beanie.
# - Retrieve products:
#     * Get all products or a specific product by ID.
# - Update an existing product:
#     * Apply changes to the product object.
#     * Save the updated product to the database.
# - Delete a product:
#     * Remove the product document from the database.
#
# Define functions like create_product, get_product, update_product, delete_product with appropriate signatures.
#
# Example:
#
# async def create_product(name: str, price: float, category: YourCategoryType, description: str = "") -> YourProductType:
#     # TODO: Implement creation logic
#     pass
