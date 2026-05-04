__all__ = ["IPositionService", "IEmployeeService", "IProductService", "IWorkCardService", "IOrderService",
           "IOrderItemService"]
from abc import abstractmethod

from typing import Protocol

from src.application.dto import (PositionDTO, PositionTotalSalaryDTO, PositionListDTO, EmployeeDTO, EmployeeListDTO,
                                 IsActiveEmployeeDTO, ProductDTO, ProductListDTO, ProductsPopularityDTO, WorkCardDTO,
                                 OrderItemDTO, OrderDTO, OrderListDTO, OrderTotalPriceDTO,
                                 OrderTotalRevenueOfEmployeeDTO, OrderTotalRevenueOfEmployeesListDTO)


class IPositionService(Protocol):
    @abstractmethod
    async def create_position(self, position: PositionDTO) -> PositionDTO:
        raise NotImplementedError()

    @abstractmethod
    async def update_position(self, position: PositionDTO) -> PositionDTO:
        raise NotImplementedError()

    @abstractmethod
    async def delete_position_by_id(self, position_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_positions(self) -> PositionListDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_position_by_id(self, position_id: int) -> PositionDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_position_total_salary(self, position_id: int) -> PositionTotalSalaryDTO:
        raise NotImplementedError()

class IEmployeeService(Protocol):
    @abstractmethod
    async def create_employee(self, employee: EmployeeDTO) -> EmployeeDTO:
        raise NotImplementedError()

    @abstractmethod
    async def update_employee(self, employee: EmployeeDTO) -> EmployeeDTO:
        raise NotImplementedError()

    @abstractmethod
    async def delete_employee_by_id(self, employee_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_employee_by_id(self, employee_id: int) -> EmployeeDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_employees(self) -> EmployeeListDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_employees_by_position_id(self, position_id: int) -> EmployeeListDTO:
        raise NotImplementedError()

    @abstractmethod
    async def is_employee_active(self, employee_id: int) -> IsActiveEmployeeDTO:
        raise NotImplementedError()

class IProductService(Protocol):
    @abstractmethod
    async def create_product(self, product: ProductDTO) -> ProductDTO:
        raise NotImplementedError()

    @abstractmethod
    async def update_product(self, product: ProductDTO) -> ProductDTO:
        raise NotImplementedError()

    @abstractmethod
    async def delete_product_by_id(self, product_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_product_by_id(self, product_id: int) -> ProductDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_products(self) -> ProductListDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_products_popularity(self) -> ProductsPopularityDTO:
        raise NotImplementedError()

class IWorkCardService(Protocol):
    @abstractmethod
    async def create_work_card(self, work_card: WorkCardDTO) -> WorkCardDTO:
        raise NotImplementedError()

    @abstractmethod
    async def update_work_card(self, work_card: WorkCardDTO) -> WorkCardDTO:
        raise NotImplementedError()

    @abstractmethod
    async def delete_work_card_by_id(self, work_card_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_work_card_by_id(self, work_card_id: int) -> WorkCardDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_work_card_by_card_number(self, card_number: str) -> WorkCardDTO:
        raise NotImplementedError()

class IOrderItemService(Protocol):
    @abstractmethod
    async def create_order_item(self, order_item: OrderItemDTO) -> OrderItemDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_order_item_by_quantity_and_product_id(self, quantity: int, product_id: int) -> OrderItemDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_order_item_by_id(self, order_item_id: int) -> OrderItemDTO:
        raise NotImplementedError()

class IOrderService(Protocol):
    @abstractmethod
    async def create_order(self, order: OrderDTO) -> OrderDTO:
        raise NotImplementedError()

    @abstractmethod
    async def update_order(self, order: OrderDTO) -> OrderDTO:
        raise NotImplementedError()

    @abstractmethod
    async def delete_order_by_id(self, order_id: int) -> None:
        raise NotImplementedError()

    @abstractmethod
    async def get_order_by_id(self, order_id: int) -> OrderDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_all_orders(self) -> OrderListDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_order_total_price_by_order_id(self, order_id: int) -> OrderTotalPriceDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_revenue_of_employee_by_employee_id(self, employee_id: int) -> OrderTotalRevenueOfEmployeeDTO:
        raise NotImplementedError()

    @abstractmethod
    async def get_revenue_of_employees(self) -> OrderTotalRevenueOfEmployeesListDTO:
        raise NotImplementedError()