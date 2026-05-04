__all__ = ["IsGreaterOrEqualNumberValidator", "CheckStringMaxLengthValidator", "CheckStringEqualLengthValidator",
           "CollectionValidator", "NoneTypeValidator", "OrderStatusEnumValidator", "DateTimeValidator",
           "BooleanValidator", "ListValidator"]
from typing import Generic, TypeVar, Callable

from datetime import datetime

from src.utils import DB_DATETIME_FORMAT
from src.utils.enums import OrderStatusEnum

T = TypeVar("T")

class BaseValidator:
    def __init__(self, validation_error_message: str | None = None) -> None:
        self.validation_error = ValueError("" if validation_error_message is None else validation_error_message)

class CheckStringMaxLengthValidator(BaseValidator):
    def __init__(self, max_length: int, validation_error_message: str | None = None) -> None:
        super().__init__(validation_error_message)
        self.max_length = max_length

    def __call__(self, value: str) -> str:
        if value is not None and len(value) > self.max_length:
            raise self.validation_error
        return value

class IsGreaterOrEqualNumberValidator(Generic[T], BaseValidator):
    def __init__(self, number: T, validation_error_message: str | None = None) -> None:
        super().__init__(validation_error_message)
        self.number = number

    def __call__(self, value: T) -> T:
        if value is not None and value < self.number:
            raise self.validation_error
        return value

class CheckStringEqualLengthValidator(BaseValidator):
    def __init__(self, string_length: int, validation_error_message: str | None = None) -> None:
        super().__init__(validation_error_message)
        self.string_length = string_length

    def __call__(self, value: str) -> str:
        if value is not None and len(value) != self.string_length:
            raise self.validation_error
        return value

class CollectionValidator(Generic[T], BaseValidator):
    def __init__(self, validator: Callable[[T], T], validation_error_message: str | None = None) -> None:
        super().__init__(validation_error_message)
        self.validator = validator

    def __call__(self, value: tuple[T, ...]) -> tuple[T, ...]:
        try:
            return tuple(self.validator(item) for item in value)
        except ValueError:
            raise self.validation_error

class NoneTypeValidator(BaseValidator):
    def __call__(self, value: str) -> str | None:
        if value in ("None", "none", "null"):
            return None
        else:
            return value

class OrderStatusEnumValidator(BaseValidator):
    def __call__(self, value: str) -> OrderStatusEnum:
        if value not in OrderStatusEnum.__members__:
            raise self.validation_error
        return OrderStatusEnum(value)

class DateTimeValidator(BaseValidator):
    def __call__(self, value: str | datetime) -> datetime:
        if isinstance(value, datetime):
            return value
        value = value.replace("T", " ")
        return datetime.strptime(
            value,
            DB_DATETIME_FORMAT
        )

class BooleanValidator(BaseValidator):
    def __call__(self, value: str | bool) -> bool:
        if isinstance(value, bool):
            return value
        if value == "true":
            return True
        elif value == "false":
            return False
        else:
            raise ValueError("Некорректное значение переменной типа bool")

class ListValidator(BaseValidator, Generic[T]):
    def __call__(self, value: list[T]) -> tuple[T, ...]:
        return tuple(value)
