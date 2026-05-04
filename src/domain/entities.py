__all__ = ["Position", "Employee", "Product", "WorkCard", "Order", "OrderItem", "BaseEntity"]
from typing import Annotated

from datetime import datetime

from pydantic import BaseModel, ConfigDict, AfterValidator, BeforeValidator

from src.utils import (CollectionValidator, CheckStringMaxLengthValidator, CheckStringEqualLengthValidator,
                       IsGreaterOrEqualNumberValidator, DB_CHAR_FIELD_MAX_LENGTH, DB_CARD_NUMBER_FIELD_LENGTH,
                       OrderStatusEnum, NoneTypeValidator)


class BaseEntity(BaseModel):
    model_config = ConfigDict(
        strict=True,
        arbitrary_types_allowed=True,
    )

class Position(BaseEntity):
    id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1))]
    title: Annotated[str, AfterValidator(CheckStringMaxLengthValidator(DB_CHAR_FIELD_MAX_LENGTH))]
    salary: Annotated[float, AfterValidator(IsGreaterOrEqualNumberValidator(0))]

    def __init__(self, position_id: int, title: str, salary: float) -> None:
        super().__init__(
            id=position_id,
            title=title,
            salary=salary
        )

class Employee(BaseEntity):
    id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1))]
    fullname: Annotated[str, AfterValidator(CheckStringMaxLengthValidator(DB_CHAR_FIELD_MAX_LENGTH))]
    position_id: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(1))]
    work_card_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1))]

    def __init__(self, employee_id: int, fullname: str, position_id: int, work_card_id: int) -> None:
        super().__init__(
            id=employee_id,
            fullname=fullname,
            position_id=position_id,
            work_card_id=work_card_id
        )

class Product(BaseEntity):
    id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1))]
    name: Annotated[str, AfterValidator(CheckStringMaxLengthValidator(DB_CHAR_FIELD_MAX_LENGTH))]
    price: Annotated[float, AfterValidator(IsGreaterOrEqualNumberValidator(0))]

    def __init__(self, product_id: int, name: str, price: float) -> None:
        super().__init__(
            id=product_id,
            name=name,
            price=price
        )

class WorkCard(BaseEntity):
    id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1))]
    card_number: Annotated[str, AfterValidator(CheckStringEqualLengthValidator(DB_CARD_NUMBER_FIELD_LENGTH))]
    issued_at: datetime
    is_active: bool
    employee_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1))]

    def __init__(self, work_card_id: int, card_number: str, issued_at: datetime, is_active: bool, employee_id: int
                 ) -> None:
        super().__init__(
            id=work_card_id,
            card_number=card_number,
            issued_at=issued_at,
            is_active=is_active,
            employee_id=employee_id
        )

class OrderItem(BaseEntity):
    id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1))]
    product_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1)),
    BeforeValidator(NoneTypeValidator())]
    quantity: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(1))]

    def __init__(self, item_id: int, product_id: int, quantity: int) -> None:
        super().__init__(
            id=item_id,
            product_id=product_id,
            quantity=quantity
        )

class Order(BaseEntity):
    id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1)),
    BeforeValidator(NoneTypeValidator())]
    created_at: datetime
    status: OrderStatusEnum
    employee_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(1))]
    order_item_ids: Annotated[tuple[int, ...], AfterValidator(CollectionValidator(IsGreaterOrEqualNumberValidator(1)))]

    def __init__(self, order_id: int, created_at: datetime, status: OrderStatusEnum, order_item_ids: tuple[int, ...],
                 employee_id: int) -> None:
        super().__init__(
            id=order_id,
            created_at=created_at,
            status=status,
            employee_id=employee_id,
            order_item_ids=order_item_ids
        )