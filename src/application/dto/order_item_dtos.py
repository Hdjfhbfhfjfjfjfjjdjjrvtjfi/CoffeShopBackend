__all__ = ["OrderItemDTO"]
from typing import Annotated

from pydantic import AfterValidator, BeforeValidator

from src.utils import IsGreaterOrEqualNumberValidator, NoneTypeValidator
from src.application.dto.base_dto import BaseDTO


class OrderItemDTO(BaseDTO):
    order_item_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id части заказа должен быть больше 0"
    )),BeforeValidator(NoneTypeValidator())]
    product_id: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id продукта должен быть больше 0"
    ))]
    quantity: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(
        0,
        "Количество продукта не может быть отрицательным"
    ))]

    def __init__(self, order_item_id: int | None, product_id: int, quantity: int) -> None:
        super().__init__(
            order_item_id=order_item_id,
            product_id=product_id,
            quantity=quantity
        )