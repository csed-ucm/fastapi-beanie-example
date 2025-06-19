"""
Module for defining database document models.

This module uses Beanie's Document base class combined with Pydantic models
to define the schema of documents stored in the MongoDB collection.
"""

from beanie import Document
from bson import ObjectId
from app.models import Product as ProductModel

class Product(Document, ProductModel):
    class Settings:
        name = "products"