__all__ = ["IPositionModelMapper", "IEmployeeModelMapper", "IWorkCardModelMapper", "IOrderItemModelMapper",
           "IProductModelMapper", "IOrderModelMapper"]
from abc import abstractmethod, ABC

from typing import Protocol, TypeVar

from tortoise import Model

from src.domain import Position, Employee, WorkCard, OrderItem, Product, Order, BaseEntity
from src.infrastructure.persistence.models import PositionModel, EmployeeModel, WorkCardModel, OrderItemModel, \
    ProductModel, OrderModel

T_Model = TypeVar("T_Model", bound=Model)
T_Entity = TypeVar("T_Entity", bound=BaseEntity)

class IToEntityModelMapper(Protocol[T_Model, T_Entity]):
    @abstractmethod
    async def to_entity(self, model: T_Model) -> T_Entity:
        raise NotImplementedError()

class IToEntityListModelMapper(Protocol[T_Model, T_Entity]):
    @abstractmethod
    async def to_entity_list(self, model_list: list[T_Model]) -> list[T_Entity]:
        raise NotImplementedError()

class IPositionModelMapper(IToEntityModelMapper[PositionModel, Position],
                           IToEntityListModelMapper[PositionModel, Position], ABC):
    pass

class IEmployeeModelMapper(IToEntityModelMapper[EmployeeModel, Employee],
                           IToEntityListModelMapper[EmployeeModel, Employee], ABC):
    pass

class IWorkCardModelMapper(IToEntityModelMapper[WorkCardModel, WorkCard], ABC):
    pass

class IOrderItemModelMapper(IToEntityModelMapper[OrderItemModel, OrderItem], ABC):
    pass

class IProductModelMapper(IToEntityModelMapper[ProductModel, Product],
                          IToEntityListModelMapper[ProductModel, Product], ABC):
    pass

class IOrderModelMapper(IToEntityModelMapper[OrderModel, Order],
                        IToEntityListModelMapper[OrderModel, Order], ABC):
    pass