"""
Module for defining API request and response schemas.

This module defines Pydantic models that represent the data structures for products
used in various API endpoints, such as creating, retrieving, and updating products.
These schemas help with data validation and serialization between the client and server.
"""


# CHALLENGE:
# Remove the current Pydantic request and response schemas.
# Your task is to define schemas to validate API communication.
#
# Requirements:
# - Create a CreateProductRequest schema for POST requests.
# - Create a CreateProductResponse schema for returning a created product.
# - Create a GetProductResponse schema for returning a product.
# - Create an UpdateProductRequest and UpdateProductResponse schemas for product updates.
#
# Ensure your schemas reuse the models defined in app/models.py where appropriate.
#
# Example:
#
# from pydantic import BaseModel
#
# class CreateProductRequest(BaseModel):
#     # TODO: Define required fields for creating a product
#     pass
#
# class CreateProductResponse(BaseModel):
#     # TODO: Define response fields including an 'id' field
#     pass

from pydantic import BaseModel
from beanie import PydanticObjectId
from typing import Optional
from app.models import Product as ProductModel

class GetAllProductsRes(BaseModel):
    products: list[ProductModel]

class GetAProductRes(ProductModel,BaseModel):
    id: PydanticObjectId

class CreateProductReq(ProductModel, BaseModel): 
    pass

class CreateProductRes(ProductModel, BaseModel):
    id: PydanticObjectId

class DeleteAProductRes(ProductModel,BaseModel):
    pass

class UpdateProductReq(ProductModel,BaseModel):

    name: Optional[str] = None
    description: Optional[str] = None
    category: Optional[category] = None
    price: Optional[float] = None
    color: Optional[str] = None
    weight: Optional[float] = None
