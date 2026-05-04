__all__ = ["OrderModelMapper", "ProductModelMapper", "EmployeeModelMapper", "PositionModelMapper",
           "OrderItemModelMapper", "WorkCardModelMapper"]
from src.domain import Order, Position, Employee, OrderItem, Product, WorkCard
from src.infrastructure.persistence.models import (OrderModel, PositionModel, EmployeeModel, OrderItemModel, ProductModel,
                                                   WorkCardModel)
from src.infrastructure.interfaces import (IOrderItemModelMapper, IPositionModelMapper, IEmployeeModelMapper,
                                           IOrderModelMapper, IProductModelMapper, IWorkCardModelMapper)


class OrderItemModelMapper(IOrderItemModelMapper):
    async def to_entity(self, model: OrderItemModel) -> OrderItem:
        return OrderItem(
            model.id,
            (await model.product.all().first()).id,
            model.quantity
        )


class PositionModelMapper(IPositionModelMapper):
    async def to_entity(self, model: PositionModel) -> Position:
        return Position(
            model.id,
            model.title,
            model.salary
        )

    async def to_entity_list(self, model_list: list[PositionModel]) -> list[Position]:
        return [await self.to_entity(model) for model in model_list]


class EmployeeModelMapper(IEmployeeModelMapper):
    async def to_entity(self, model: EmployeeModel) -> Employee:
        return Employee(
            model.id,
            model.fullname,
            position.id if (position := await model.position.all().first()) is not None else None,
            work_card.id if (work_card := await model.work_card) is not None else None
        )

    async def to_entity_list(self, model_list: list[EmployeeModel]) -> list[Employee]:
        return [await self.to_entity(model) for model in model_list]


class OrderModelMapper(IOrderModelMapper):
    async def to_entity(self, model: OrderModel) -> Order:
        return Order(
            model.id,
            model.created_at,
            model.status,
            tuple(order_item.id for order_item in await model.order_items.all()),
            employee.id if (employee := (await model.employee.all().first())) is not None else None
        )

    async def to_entity_list(self, model_list: list[OrderModel]) -> list[Order]:
        return [await self.to_entity(model) for model in model_list]


class ProductModelMapper(IProductModelMapper):
    async def to_entity(self, model: ProductModel) -> Product:
        return Product(
            model.id,
            model.name,
            model.price,
        )

    async def to_entity_list(self, model_list: list[ProductModel]) -> list[Product]:
        return [await self.to_entity(model) for model in model_list]


class WorkCardModelMapper(IWorkCardModelMapper):
    async def to_entity(self, model: WorkCardModel) -> WorkCard:
        return WorkCard(
            model.id,
            model.card_number,
            model.issued_at,
            model.is_active,
            employee.id if (employee := (await model.employee)) is not None else None
        )

