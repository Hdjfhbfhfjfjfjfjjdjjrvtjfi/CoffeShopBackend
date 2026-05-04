__all__ = ["PositionDTO", "PositionListDTO", "PositionTotalSalaryDTO"]
from typing import Annotated
from pydantic import BeforeValidator, AfterValidator

from src.utils import (CheckStringMaxLengthValidator, IsGreaterOrEqualNumberValidator, NoneTypeValidator,
                       DB_CHAR_FIELD_MAX_LENGTH)
from src.application.dto.base_dto import BaseDTO


class PositionDTO(BaseDTO):
    position_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id должности должен быть больше 0"
    )), BeforeValidator(NoneTypeValidator())] = None
    title: Annotated[str, AfterValidator(CheckStringMaxLengthValidator(
        DB_CHAR_FIELD_MAX_LENGTH,
        f"Максимальная длина названия должности должна не превышать {DB_CHAR_FIELD_MAX_LENGTH}"
    ))]
    salary: Annotated[float, AfterValidator(IsGreaterOrEqualNumberValidator(
        float(0),
        "Зарплата должности не может быть отрицательной"
    ))]

    def __init__(self, position_id: int | None, title: str, salary: float) -> None:
        super().__init__(
            position_id=position_id,
            title=title,
            salary=salary
        )

class PositionListDTO(BaseDTO):
    positions: list[PositionDTO]

    def __init__(self, positions: list[PositionDTO]) -> None:
        super().__init__(
            positions = positions
        )

class PositionTotalSalaryDTO(BaseDTO):
    position_id: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id должности должен быть больше 0"
    ))]
    total_salary: Annotated[float, AfterValidator(IsGreaterOrEqualNumberValidator(
        float(0),
        "Зарплата всех сотрудников данной должности не может быть отрицательной"
    ))]

    def __init__(self, position_id: int, total_salary: float) -> None:
        super().__init__(
            position_id=position_id,
            total_salary=total_salary
        )