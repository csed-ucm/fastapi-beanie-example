"""
Module for defining Pydantic models for the application.

This module defines the data models for Product and Category, which are used
to validate and serialize the data passed between the API client and the server.
"""

from pydantic import BaseModel, Field, AfterValidator
from typing import Annotated

# SETH'S CODE STARTS HERE


def end_with_99(value: float) -> float:
    number_string = str(value)
    
    if "." in number_string:
        number_string = number_string.split(".")
        if number_string[1] != "99":
            raise ValueError(f"{value} must end in .99 (e.g. 19.99)")
        else:
            return value
    else:
        raise ValueError(f"{value} must end in .99 (e.g. 19.99)")


class Category(BaseModel):
    name: str = Field(
        title = "Name",
        description = "Name of the field",
        min_length= 1, 
        max_length=100,
        pattern=r"^[\w\s&-\.]+$"
    )

    description: str = Field(
        title = "Description",
        description = "Description of category",
        min_length=1, 
        max_length=1000
    )


class Product(BaseModel):
    name: str = Field(
        title = "Name",
        description = "Name of the Product",
        min_length= 1, 
        max_length=100,
        pattern=r"^[\w\s&-\.]+$"
    )


    description: str = Field(
        title = "Description",
        description = "Description of Product",
        min_length=1, 
        max_length=1000
    )

    category: Category

    price: Annotated[
        float, 
        Field(gt=0, lt=100000,  json_schema_extra={
            "float_places": 2
        }),
        AfterValidator(end_with_99),
    ]