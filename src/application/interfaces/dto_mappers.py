__all__ = ["IEmployeeDTOMapper", "IOrderDTOMapper", "IProductDTOMapper", "IWorkCardDTOMapper","IPositionDTOMapper",
           "IOrderItemDTOMapper"]
from abc import abstractmethod

from typing import Protocol

from src.domain import Employee, Order, OrderItem, Position, Product, WorkCard
from src.application.dto import (EmployeeDTO, IsActiveEmployeeDTO, EmployeeListDTO, OrderDTO, OrderListDTO,
                                 OrderTotalPriceDTO, OrderTotalRevenueOfEmployeeDTO,
                                 OrderTotalRevenueOfEmployeesListDTO, PositionDTO, PositionListDTO,
                                 PositionTotalSalaryDTO, ProductDTO, ProductListDTO, ProductPopularityDTO,
                                 ProductsPopularityDTO, WorkCardDTO, OrderItemDTO)


class IEmployeeDTOMapper(Protocol):
    @abstractmethod
    def to_dto(self, employee: Employee) -> EmployeeDTO:
        raise NotImplementedError()

    @abstractmethod
    def from_dto(self, employee_dto: EmployeeDTO) -> Employee:
        raise NotImplementedError()

    @abstractmethod
    def is_active_dto(self, is_fired: bool, employee_id: int) -> IsActiveEmployeeDTO:
        raise NotImplementedError()

    @abstractmethod
    def to_list_dto(self, employees: list[Employee]) -> EmployeeListDTO:
        raise NotImplementedError()

class IOrderDTOMapper(Protocol):
    @abstractmethod
    def to_dto(self, order: Order) -> OrderDTO:
        raise NotImplementedError()

    @abstractmethod
    def from_dto(self, order_dto: OrderDTO) -> Order:
        raise NotImplementedError()

    @abstractmethod
    def to_list_dto(self, orders: list[Order]) -> OrderListDTO:
        raise NotImplementedError()

    @abstractmethod
    def to_order_total_price_dto(self, order_id: int, total_price: float) -> OrderTotalPriceDTO:
        raise NotImplementedError()

    @abstractmethod
    def to_order_total_revenue_of_employee_dto(self, employee_id: int, revenue: float
                                               ) -> OrderTotalRevenueOfEmployeeDTO:
        raise NotImplementedError()

    @abstractmethod
    def to_order_total_revenue_of_employees_list_dto(self, employees_revenues: list[tuple[int, float]]
                                                     ) -> OrderTotalRevenueOfEmployeesListDTO:
        raise NotImplementedError()

class IOrderItemDTOMapper(Protocol):
    @abstractmethod
    def to_dto(self, order_item: OrderItem) -> OrderItemDTO:
        raise NotImplementedError()

    @abstractmethod
    def from_dto(self, order_item_dto: OrderItemDTO) -> OrderItem:
        raise NotImplementedError()

class IPositionDTOMapper(Protocol):
    @abstractmethod
    def to_dto(self, position: Position) -> PositionDTO:
        raise NotImplementedError()

    @abstractmethod
    def from_dto(self, position_dto: PositionDTO) -> Position:
        raise NotImplementedError()

    @abstractmethod
    def to_list_dto(self, positions: list[Position]) -> PositionListDTO:
        raise NotImplementedError()

    @abstractmethod
    def to_position_total_salary_dto(self, position_id: int, total_salary: float) -> PositionTotalSalaryDTO:
        raise NotImplementedError()

class IProductDTOMapper(Protocol):
    @abstractmethod
    def to_dto(self, product: Product) -> ProductDTO:
        raise NotImplementedError()

    @abstractmethod
    def from_dto(self, product_dto: ProductDTO) -> Product:
        raise NotImplementedError()

    @abstractmethod
    def to_list_dto(self, products: list[Product]) -> ProductListDTO:
        raise NotImplementedError()

    @abstractmethod
    def to_product_popularity_dto(self, products_id: int, share_of_total_sales: float) -> ProductPopularityDTO:
        raise NotImplementedError()

    @abstractmethod
    def to_products_popularity_dto(self, products_popularity: list[tuple[int, float]]) -> ProductsPopularityDTO:
        raise NotImplementedError()

class IWorkCardDTOMapper(Protocol):
    @abstractmethod
    def to_dto(self, work_card: WorkCard) -> WorkCardDTO:
        raise NotImplementedError()

    @abstractmethod
    def from_dto(self, work_card_dto: WorkCardDTO) -> WorkCard:
        raise NotImplementedError()