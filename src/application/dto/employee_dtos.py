__all__ = ["EmployeeDTO", "IsActiveEmployeeDTO", "EmployeeListDTO"]
from typing import Annotated

from pydantic import AfterValidator, BeforeValidator

from src.utils import IsGreaterOrEqualNumberValidator, CheckStringMaxLengthValidator, DB_CHAR_FIELD_MAX_LENGTH, \
    NoneTypeValidator
from src.application.dto.base_dto import BaseDTO


class EmployeeDTO(BaseDTO):
    employee_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id сотрудника должен быть больше 0"
    )), BeforeValidator(NoneTypeValidator())]
    fullname: Annotated[str, AfterValidator(CheckStringMaxLengthValidator(
        DB_CHAR_FIELD_MAX_LENGTH,
        f"Максимальная длина имени и фамилии сотрудника должна не превышать "
        f"{DB_CHAR_FIELD_MAX_LENGTH}"
    ))]
    position_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id должности должен быть больше 0"
    )), BeforeValidator(NoneTypeValidator())]
    work_card_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id карточки сотрудника должен быть больше 0"
    )), BeforeValidator(NoneTypeValidator())]

    def __init__(self, employee_id: int | None, fullname: str, position_id: int, work_card_id: int) -> None:
        super().__init__(
            employee_id=employee_id,
            fullname=fullname,
            position_id=position_id,
            work_card_id=work_card_id
        )

class EmployeeListDTO(BaseDTO):
    employees: list[EmployeeDTO]

    def __init__(self, employees: list[EmployeeDTO]) -> None:
        super().__init__(
            employees=employees
        )

class IsActiveEmployeeDTO(BaseDTO):
    employee_id: Annotated[int, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id сотрудника должен быть больше 0"
    ))]
    is_active: bool

    def __init__(self, employee_id: int, is_active: bool) -> None:
        super().__init__(
            employee_id=employee_id,
            is_active=is_active
        )