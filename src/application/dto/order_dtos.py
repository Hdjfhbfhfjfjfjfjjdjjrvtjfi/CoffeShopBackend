__all__ = ["OrderDTO", "OrderListDTO", "OrderTotalPriceDTO", "OrderTotalRevenueOfEmployeeDTO",
           "OrderTotalRevenueOfEmployeesListDTO"]
from typing import Annotated

from datetime import datetime

from pydantic import AfterValidator, BeforeValidator, field_serializer

from src.utils import (OrderStatusEnum, IsGreaterOrEqualNumberValidator, CheckStringMaxLengthValidator,
                       DB_CHAR_FIELD_MAX_LENGTH, CollectionValidator, OrderStatusEnumValidator, NoneTypeValidator,
                       DateTimeValidator, DB_DATETIME_FORMAT, ListValidator)
from src.application.dto.base_dto import BaseDTO


class OrderDTO(BaseDTO):
    order_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id заказа должен быть больше 0"
    )),
    BeforeValidator(NoneTypeValidator())]
    created_at: Annotated[datetime, BeforeValidator(DateTimeValidator())]
    status: Annotated[OrderStatusEnum, BeforeValidator(
        OrderStatusEnumValidator()
    ),
    AfterValidator(CheckStringMaxLengthValidator(
        DB_CHAR_FIELD_MAX_LENGTH,
        f"Максимальная статуса заказа должна не превышать {DB_CHAR_FIELD_MAX_LENGTH}"
    ))]
    employee_id:  Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id сотрудника должен быть больше 0"
    ))]
    order_item_ids: Annotated[tuple[int, ...], AfterValidator(CollectionValidator(
        IsGreaterOrEqualNumberValidator(1),
        "Id части заказа должен быть больше 0"
    )),BeforeValidator(ListValidator())]

    @field_serializer("created_at")
    def serialize_created_at(self, value: datetime) -> str:
        return value.strftime(DB_DATETIME_FORMAT)

    def __init__(self, order_id: int | None, created_at: datetime, status: OrderStatusEnum, employee_id: int,
                 order_item_ids: tuple[int, ...]) -> None:
        super().__init__(
            order_id=order_id,
            created_at=created_at,
            status=status,
            employee_id=employee_id,
            order_item_ids=order_item_ids
        )

class OrderListDTO(BaseDTO):
    orders: list[OrderDTO]

    def __init__(self, orders: list[OrderDTO]) -> None:
        super().__init__(
            orders=orders
        )

class OrderTotalPriceDTO(BaseDTO):
    order_id: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id заказа должен быть больше 0"
    ))]
    total_price: Annotated[float, AfterValidator(IsGreaterOrEqualNumberValidator(
        float(0),
        "Цена заказа не может быть отрицательной"
    ))]
    def __init__(self, order_id: int, total_price: float) -> None:
        super().__init__(
            order_id=order_id,
            total_price=total_price
        )

class OrderTotalRevenueOfEmployeeDTO(BaseDTO):
    employee_id: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id сотрудника должен быть больше 0"
    ))]
    revenue: Annotated[float, AfterValidator(IsGreaterOrEqualNumberValidator(
        float(0),
        "Выручка сотрудника не может быть отрицательной"
    ))]

    def __init__(self, employee_id: int, revenue: float) -> None:
        super().__init__(
            employee_id=employee_id,
            revenue=revenue
        )

class OrderTotalRevenueOfEmployeesListDTO(BaseDTO):
    total_revenues: list[OrderTotalRevenueOfEmployeeDTO]

    def __init__(self, total_revenues: list[OrderTotalRevenueOfEmployeeDTO]) -> None:
        super().__init__(
            total_revenues=total_revenues
        )
