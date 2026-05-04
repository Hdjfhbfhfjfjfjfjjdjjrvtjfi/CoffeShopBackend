__all__ = ["SqliteDateTimeField"]
from typing import Any

from datetime import datetime

from tortoise import Model
from tortoise.fields import Field


class SqliteDateTimeField(Field[datetime]):
    field_type = datetime
    SQL_TYPE = "VARCHAR"

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)

    def to_python_value(self, value: Any) -> datetime | None:
        if value is None or isinstance(value, datetime):
            return value
        return datetime.strptime(value, "%Y-%m-%d %H:%M:%S")

    def to_db_value(self, value: Any, instance: type[Model] | Model) -> str | None:
        self.validate(value)
        if value is None:
            return value
        return datetime.strftime(value, "%Y-%m-%d %H:%M:%S")