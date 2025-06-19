import typing
from typing import Optional
from functools import wraps
from fastapi import HTTPException

from app.exceptions import APIException
from app.actions import get_product
from app.models import Product as ProductModel

@typing.no_type_check
def http_request_dependency(func):
    """
    A decorator to wrap asynchronous functions that interact with HTTP requests.

    This decorator catches APIException errors raised within the wrapped function and converts
    them into FastAPI's HTTPException with the appropriate status code and detail message.

    Args:
        func (Callable): The asynchronous function to wrap.

    Returns:
        Callable: The wrapped function that raises HTTPException on API errors.
    """

    @wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            # Call the wrapped function with provided arguments.
            return await func(*args, **kwargs)
        except APIException as e:
            # Convert APIException into HTTPException with corresponding code and message.
            raise HTTPException(status_code=e.code, detail=str(e))

    return wrapper


# SETH'S CODE STARTS HERE


@http_request_dependency
async def get_product_with_id(id: str) -> Optional[ProductModel]:
    try:
        product = await get_product(id)
        return product
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))