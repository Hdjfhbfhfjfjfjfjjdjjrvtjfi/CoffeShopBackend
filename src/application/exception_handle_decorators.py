__all__ = ["save_exception_handle", "get_exception_handle"]
from functools import wraps

from tortoise.exceptions import OperationalError, IncompleteInstanceError, MultipleObjectsReturned, DoesNotExist

from src.domain import EntitySaveError, EntityNotFoundError, MultipleEntityFoundError


def save_exception_handle(incomplete_instance_error_message: str, operational_error_message: str):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except IncompleteInstanceError:
                raise EntitySaveError(incomplete_instance_error_message)
            except OperationalError:
                raise EntitySaveError(operational_error_message)
        return wrapper
    return decorator

def get_exception_handle(multiple_objects_returned_message: str, does_not_exist_message: str):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await func(*args, **kwargs)
            except MultipleObjectsReturned:
                raise MultipleEntityFoundError(multiple_objects_returned_message)
            except DoesNotExist:
                raise EntityNotFoundError(does_not_exist_message)
        return wrapper
    return decorator