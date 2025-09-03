"""
Module for defining API request and response schemas.

This module defines Pydantic models that represent the data structures for products
used in various API endpoints, such as creating, retrieving, and updating products.
These schemas help with data validation and serialization between the client and server.
"""

from typing import Optional

from beanie import PydanticObjectId
from pydantic import BaseModel, Field

from app.models import Product, Category


class GetProductResponse(Product, BaseModel):

    id: PydanticObjectId


class GetAllProductsResponse(BaseModel):

    products: list[GetProductResponse]


class CreateProductRequest(Product, BaseModel):
    pass


class CreateProductResponse(GetProductResponse, BaseModel):
    pass


class UpdateProductRequest(Product, BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[Category] = None


class UpdateProductResponse(GetProductResponse, BaseModel):
    pass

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
