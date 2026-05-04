__all__ = ["WorkCardDTO"]
from typing import Annotated

from datetime import datetime

from pydantic import AfterValidator, BeforeValidator, field_serializer

from src.utils import IsGreaterOrEqualNumberValidator, CheckStringEqualLengthValidator, DB_CARD_NUMBER_FIELD_LENGTH, \
    NoneTypeValidator, DateTimeValidator, BooleanValidator, DB_DATETIME_FORMAT
from src.application.dto.base_dto import BaseDTO


class WorkCardDTO(BaseDTO):
    work_card_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id карточки сотрудника должен быть больше 0"
    )),BeforeValidator(NoneTypeValidator())]
    card_number: Annotated[str, AfterValidator(CheckStringEqualLengthValidator(
        DB_CARD_NUMBER_FIELD_LENGTH,
        f"Длинна номера карточки должна быть равна {DB_CARD_NUMBER_FIELD_LENGTH}"
    ))]
    issued_at: Annotated[datetime, BeforeValidator(DateTimeValidator())]
    is_active: Annotated[bool, BeforeValidator(BooleanValidator())]
    employee_id: Annotated[int | None, AfterValidator(IsGreaterOrEqualNumberValidator(
        1,
        "Id сотрудника должен быть больше 0"
    )),BeforeValidator(NoneTypeValidator())]

    @field_serializer("issued_at")
    def serialize_issued_at(self, value: datetime) -> str:
        return value.strftime(DB_DATETIME_FORMAT)

    def __init__(self, work_card_id: int | None, card_number: str, issued_at: datetime, is_active: bool,
                 employee_id: int | None) -> None:
        super().__init__(
            work_card_id=work_card_id,
            card_number=card_number,
            issued_at=issued_at,
            is_active=is_active,
            employee_id=employee_id
        )