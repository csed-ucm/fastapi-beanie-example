import typing
from functools import wraps

from app.exceptions import InternalServerError

# Seth's imports
from fastapi import HTTPException, Query
from typing import Optional
from bson import ObjectId
from app.documents import Product
from app.models import Product as ProductModel
from app.models import Category as CategoryModel
from app.exceptions import BadRequest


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

async def create_product(product_data: ProductModel) -> ProductModel:
    
    # ensure the same category has the same description
    same_category_product = await Product.find(Product.category.name == product_data.category.name).first_or_none()
    if same_category_product and same_category_product.category.name != product_data.category.name:
        raise HTTPException(
            status_code = 400,
            detail = "You can't have the same category name with a different description"
        )
        
    # ensure the product doesn't exist already (has the same name as existing item)
    same_name_product = await Product.find(Product.name == product_data.name).first_or_none()
    if same_name_product:
        raise BadRequest("You can't have the same name as another Product!!")
        # raise HTTPException(
        #     status_code = 400,
        #     detail = "You can't have the same name as another Product!"
        # )

    # add the product
    item = Product(**product_data.dict())
    try:
        await item.insert()
        return item
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = f"Something went wrong when trying to add the product -> {str(e)}!"
    )


async def get_product(given_id: str | None = None) -> Optional[ProductModel]:

    # if no id given, get all products, handle case if products can't be gotten
    if not given_id:
        try:
            items = await Product.find_all().to_list()
            return items
        except Exception as e:
            raise HTTPException(
            status_code = 500,
            detail = f"Something went wrong when trying to get the products -> {str(e)}!"
        )
    
    # if id given, Search for the product, handle case if product can't be gotten
    item = None
    try:
        item = await Product.find_one(Product.id == ObjectId(given_id))
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = f"Something went wrong when trying to get the product -> {str(e)}!"
    )

    # if product could be gotten but doesn't exist
    if not item:
        raise HTTPException(status_code = 400, detail = "Product doesn't exist!")
    else:
        return item


async def delete_product(given_id: str) -> Optional[ProductModel]:
    
    # search for the product
    item = await Product.find_one(Product.id == ObjectId(given_id))

    if not item:
        raise HTTPException(
            status_code = 400,
            detail = "You can't delete a product that doesn't exist!"
        )
    
    try: 
        await item.delete()
        return ProductModel(**item.dict())
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = f"Something went wrong when trying to delete the product -> {str(e)}!"
    )

async def update_product(given_id:str, 
        name: Optional[str] = None,
        category: Optional[CategoryModel] = None,
        description: Optional[str] = None,
        color: Optional[str] = None,
        price: Optional[float] = None,
        weight: Optional[float] = None
    ) -> ProductModel:

    # # first verify the product exist
    item = await Product.find_one(Product.id == ObjectId(given_id))
    if not item:
        raise HTTPException(
            status_code = 400,
            detail = "You can't update a product that doesn't exist!"
        )

    # update the item
    if name:
        item.name = name
    if category:
        item.category.name = category.name
        item.category.description = category.description
    if description:
        item.description = description
    if price:
        item.price = price
    if weight:
        item.weight = weight
    if color:
        item.color = color

    try:
        await item.save()
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = f"Something went wrong when trying to update the product -> {str(e)}!"
    )

    try:
        item = await Product.find_one(Product.id == ObjectId(given_id))
        return item
    except Exception as e:
        raise HTTPException(
        status_code = 500,
        detail = f"Something went wrong when trying to return the product -> {str(e)}!"
    )