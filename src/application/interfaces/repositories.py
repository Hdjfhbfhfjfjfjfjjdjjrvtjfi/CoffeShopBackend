__all__ = ["IPositionRepository", "IEmployeeRepository", "IWorkCardRepository", "IProductRepository",
           "IOrderRepository", "IOrderItemRepository"]
from abc import abstractmethod

from typing import Protocol

from src.domain import Position, Employee, Product, OrderItem, Order, WorkCard


class IPositionRepository(Protocol):
    @abstractmethod
    async def create_position(self, position: Position) -> Position:
        raise NotImplementedError()

    @abstractmethod
    async def get_position_by_id(self, position_id: int) -> Position:
        raise NotImplementedError()

    @abstractmethod
    async def delete_position_by_id(self, position_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_positions(self) -> list[Position]:
        raise NotImplementedError()

    @abstractmethod
    async def update_position(self, position: Position) -> Position:
        raise NotImplementedError()

class IEmployeeRepository(Protocol):
    @abstractmethod
    async def update_employee(self, employee: Employee) -> Employee:
        raise NotImplementedError()

    @abstractmethod
    async def create_employee(self, employee: Employee) -> Employee:
        raise NotImplementedError()

    @abstractmethod
    async def delete_employee_by_id(self, employee_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_employees(self) -> list[Employee]:
        raise NotImplementedError()

    @abstractmethod
    async def get_employee_count_by_position_id(self, position_id: int) -> int:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_employees_by_position_id(self, position_id: int) -> list[Employee]:
        raise NotImplementedError()

    @abstractmethod
    async def get_employee_by_id(self, employee_id: int) -> Employee:
        raise NotImplementedError()

    @abstractmethod
    async def is_employee_active_by_id(self, employee_id: int) -> bool:
        raise NotImplementedError()

class IWorkCardRepository(Protocol):
    @abstractmethod
    async def update_work_card(self, work_card: WorkCard) -> WorkCard:
        raise NotImplementedError()

    @abstractmethod
    async def create_work_card(self, work_card: WorkCard) -> WorkCard:
        raise NotImplementedError()

    @abstractmethod
    async def delete_work_card_by_id(self, work_card_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_work_card_by_id(self, work_card_id: int) -> WorkCard:
        raise NotImplementedError()

    @abstractmethod
    async def get_work_card_by_card_number(self, card_number: str) -> WorkCard:
        raise NotImplementedError()

class IProductRepository(Protocol):
    @abstractmethod
    async def create_product(self, product: Product) -> Product:
        raise NotImplementedError()

    @abstractmethod
    async def update_product(self, product: Product) -> Product:
        raise NotImplementedError()

    @abstractmethod
    async def delete_product_by_id(self, product_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_product_by_id(self, product_id: int) -> Product:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_products(self) -> list[Product]:
        raise NotImplementedError()

class IOrderItemRepository(Protocol):
    @abstractmethod
    async def create_order_item(self, order_item: OrderItem) -> OrderItem:
        raise NotImplementedError()

    @abstractmethod
    async def get_order_item_by_quantity_and_product_id(self, quantity: int, product_id: int) -> OrderItem:
        raise NotImplementedError()

    @abstractmethod
    async def get_order_item_by_id(self, order_item_id: int) -> OrderItem:
        raise NotImplementedError()

class IOrderRepository(Protocol):
    @abstractmethod
    async def create_order(self, order: Order) -> Order:
        raise NotImplementedError()

    @abstractmethod
    async def delete_order_by_id(self, order_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_order_by_id(self, order_id: int) -> Order:
        raise NotImplementedError()

    @abstractmethod
    async def update_order(self, order: Order) -> Order:
        raise NotImplementedError()

    @abstractmethod
    async def get_order_count(self) -> int:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_orders(self) -> list[Order]:
        raise NotImplementedError()

    @abstractmethod
    async def get_count_of_orders_containing_product_by_product_id(self, product_id: int) -> int:
        raise NotImplementedError()

    @abstractmethod
    async def get_orders_of_employee_by_employee_id(self, employee_id: int) -> list[Order]:
        raise NotImplementedError()