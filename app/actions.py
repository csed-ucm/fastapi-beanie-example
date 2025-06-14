import typing
from functools import wraps

from app.exceptions import InternalServerError

# Seth's imports
from app.documents import Product
from app.models import Product as ProductModel
from typing import Optional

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
        raise HTTPException(
            status_code = 400,
            detail = "You can't have the same name as another Product!"
        )

    # add the product
    item = Product(**product_data.dict())
    try:
        await item.insert()
    except Exception as e:
        raise e
    else:
        print("item has been added")
        return item

async def get_product(name: str) -> Optional[ProductModel]:
    
    # Search for the product
    return await Product.find(Product.name == name).first_or_none()