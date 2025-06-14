from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI

from app.api import router as api_router
from app.config import get_settings
from app.mongo import init_mongo



# Seth's code
import asyncio
from app.models import Product as ProductModel
from app.actions import create_product
from app.actions import get_product
from app.actions import delete_product
from app.actions import update_product

dummy_product = {
    "name": "Vegan Chocolate Protein Powder",
    "description": "A high-quality vegan protein supplement made from pea and rice protein.",
    "category": {
        "name": "Supplements",
        "description": "Health and wellness supplements for fitness and general well-being."
    },
    "price": 19.99,
    "color": "Green",
    "weight": 500.0
}

dummy_product2 = {
    "name": "Vegan Vanilla Protein Powder",
    "description": "A high-quality vegan protein supplement made from pea and rice protein.",
    "category": {
        "name": "Supplements",
        "description": "Health and wellness supplements for fitness and general well-being."
    },
    "price": 29.99,
    "color": "Red",
    "weight": 530.0
}


# Load application settings from environment or configuration.
SETTINGS = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """
    Application lifespan context manager for FastAPI.

    This context manager handles startup and shutdown events for the application.
    On startup, it connects to MongoDB by calling init_mongo().
    On shutdown, any required cleanup logic (e.g., closing database connections)
    can be added here.

    Args:
        app (FastAPI): The FastAPI application instance.

    Yields:
        None: Control is yielded back after startup actions.
    """
    # Connect to MongoDB during app startup
    await init_mongo()
    # product = ProductModel(**dummy_product)
    # inserted = await create_product(product)
    # print(inserted)
    # name = "Vegan Chocolate Protein Powder"
    # found = await get_product(name)
    # print(found)
    # product2 = ProductModel(**dummy_product2)
    # inserted2 = await create_product(product2)
    # print(inserted2)
    # deleted = await delete_product("Vegan Vanilla Protein Powder")
    # print(deleted)
    updated_product = ProductModel(**dummy_product2)
    updated = await update_product("Vegan Chocolate Protein Powder", updated_product)
    # print(updated)


    yield
    # TODO: Add cleanup logic during shutdown (e.g., disconnect MongoDB)


# Create a FastAPI application instance, using the custom lifespan context manager.
app = FastAPI(lifespan=lifespan)

# Include API routes for product management.
# The "api_router" contains all the endpoint definitions and is mounted under "/products".
app.include_router(api_router, prefix="/products")
