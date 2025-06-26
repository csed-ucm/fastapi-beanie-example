"""
Module for defining API request and response schemas.

This module defines Pydantic models that represent the data structures for products
used in various API endpoints, such as creating, retrieving, and updating products.
These schemas help with data validation and serialization between the client and server.
"""

from pydantic import BaseModel, Field, AfterValidator
from beanie import PydanticObjectId
from typing import Optional, Annotated
from app.models import Product as ProductModel
from app.models import Category as CategoryModel
from app.models import end_with_99


class GetAProductRes(ProductModel,BaseModel):
    id: PydanticObjectId

class GetAllProductsRes(BaseModel):
    products: list[GetAProductRes]

class CreateProductReq(ProductModel, BaseModel): 
    pass

class CreateProductRes(ProductModel, BaseModel):
    id: PydanticObjectId

class UpdateProductReq(BaseModel):

    name: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100,
        pattern=r"^[\w\s&\-\.]+$"
    )

    description: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=1000
    )
    category: Optional[CategoryModel] = None

    price: Optional[Annotated[
        float,
        Field(gt=0, lt=100000, json_schema_extra={
            "float_places": 2
        }),
        AfterValidator(end_with_99)
    ]] = None

    