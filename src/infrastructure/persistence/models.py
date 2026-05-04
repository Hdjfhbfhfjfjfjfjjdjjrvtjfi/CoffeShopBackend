__all__ = ["PositionModel", "EmployeeModel", "WorkCardModel", "ProductModel", "OrderModel", "OrderItemModel"]
from tortoise import Model
from tortoise.fields import (BigIntField, CharField, FloatField, ManyToManyField, OneToOneField, ManyToManyRelation,
                             OnDelete, BooleanField, CharEnumField, OneToOneRelation)

from src.utils import DB_CHAR_FIELD_MAX_LENGTH, DB_CARD_NUMBER_FIELD_LENGTH, OrderStatusEnum
from src.infrastructure.persistence.custom_fields import SqliteDateTimeField

class PositionModel(Model):
    id: BigIntField = BigIntField(
        pk=True
    )
    title: CharField = CharField(
        max_length=DB_CHAR_FIELD_MAX_LENGTH,
        null=False
    )
    salary: FloatField = FloatField(
        null=False
    )
    employees: ManyToManyRelation["EmployeeModel"] = ManyToManyField(
        "models.EmployeeModel",
        on_delete=OnDelete.NO_ACTION,
        related_name="position"
    )

class EmployeeModel(Model):
    id: BigIntField = BigIntField(
        pk=True
    )
    fullname: CharField = CharField(
        max_length=DB_CHAR_FIELD_MAX_LENGTH,
        null=False
    )
    position: ManyToManyRelation["PositionModel"]
    orders: ManyToManyRelation["OrderModel"]
    work_card: OneToOneRelation["WorkCardModel"] = OneToOneField(
        "models.WorkCardModel",
        on_delete=OnDelete.SET_NULL,
        related_name="employee",
        null=True
    )

class WorkCardModel(Model):
    id: BigIntField = BigIntField(
        pk=True
    )
    card_number: CharField = CharField(
        max_length=DB_CARD_NUMBER_FIELD_LENGTH,
        null=False,
        unique=True
    )
    issued_at: SqliteDateTimeField = SqliteDateTimeField(
        null=False
    )
    is_active: BooleanField = BooleanField(
        null=False
    )
    employee: OneToOneRelation["EmployeeModel"]

class ProductModel(Model):
    id: BigIntField = BigIntField(
        pk=True
    )
    name: CharField = CharField(
        max_length=DB_CHAR_FIELD_MAX_LENGTH,
        null=False
    )
    price: FloatField = FloatField(
        null=False
    )

    order_items: ManyToManyRelation["OrderItemModel"] = ManyToManyField(
        "models.OrderItemModel",
        on_delete=OnDelete.CASCADE,
        related_name="product"
    )

class OrderItemModel(Model):
    id: BigIntField = BigIntField(
        pk=True
    )
    quantity: BigIntField = BigIntField(
        null=False
    )
    product: ManyToManyRelation["ProductModel"]

class OrderModel(Model):
    id: BigIntField = BigIntField(
        pk=True
    )
    created_at: SqliteDateTimeField = SqliteDateTimeField(
        null=False
    )
    status: CharField = CharEnumField(
        enum_type=OrderStatusEnum,
        max_length=DB_CHAR_FIELD_MAX_LENGTH,
        null=False
    )
    employee: ManyToManyRelation["EmployeeModel"] = ManyToManyField(
        "models.EmployeeModel",
        on_delete=OnDelete.NO_ACTION,
        related_name="orders"
    )
    order_items: ManyToManyRelation["OrderItemModel"] = ManyToManyField(
        "models.OrderItemModel",
        on_delete=OnDelete.NO_ACTION
    )