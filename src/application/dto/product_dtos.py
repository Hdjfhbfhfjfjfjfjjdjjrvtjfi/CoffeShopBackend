__all__ = ["ProductDTO", "ProductListDTO", "ProductPopularityDTO", "ProductsPopularityDTO"]
from typing import Annotated

from pydantic import AfterValidator, BeforeValidator

from src.utils import (IsGreaterOrEqualNumberValidator, CheckStringMaxLengthValidator, DB_CHAR_FIELD_MAX_LENGTH,
                       NoneTypeValidator)
from src.application.dto.base_dto import BaseDTO


class ProductDTO(BaseDTO):
    product_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id продукта должен быть больше 0"
    )),BeforeValidator(NoneTypeValidator())]
    name: Annotated[str, AfterValidator(CheckStringMaxLengthValidator(
        DB_CHAR_FIELD_MAX_LENGTH,
        f"Максимальная длина названия продукта должна не превышать {DB_CHAR_FIELD_MAX_LENGTH}"
    ))]
    price: Annotated[float, AfterValidator(IsGreaterOrEqualNumberValidator(
        float(0),
        "Цена продукта не может быть отрицательной"
    ))]

    def __init__(self, product_id: int | None, name: str, price: float) -> None:
        super().__init__(
            product_id=product_id,
            name=name,
            price=price
        )

class ProductListDTO(BaseDTO):
    products: list[ProductDTO]

    def __init__(self, products: list[ProductDTO]) -> None:
        super().__init__(
            products=products
        )

class ProductPopularityDTO(BaseDTO):
    product_id: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id продукта должен быть больше 0"
    ))]
    share_of_total_sales: Annotated[float, AfterValidator(IsGreaterOrEqualNumberValidator(
        float(0),
        "Доля продукта от общих продаж не может быть отрицательной"
    ))]

    def __init__(self, product_id: int, share_of_total_sales: float) -> None:
        super().__init__(
            product_id=product_id,
            share_of_total_sales=share_of_total_sales
        )

class ProductsPopularityDTO(BaseDTO):
    products_popularity: list[ProductPopularityDTO]

    def __init__(self, products_popularity: list[ProductPopularityDTO]) -> None:
        super().__init__(
            products_popularity=products_popularity
        )