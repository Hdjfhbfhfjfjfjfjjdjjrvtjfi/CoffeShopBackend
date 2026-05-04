__all__ = ["OrderDTOMapper", "ProductDTOMapper", "EmployeeDTOMapper", "PositionDTOMapper", "OrderItemDTOMapper",
           "WorkCardDTOMapper"]
from src.domain import Order, Product, Employee, OrderItem, WorkCard, Position
from src.application.dto import (OrderTotalRevenueOfEmployeesListDTO, OrderTotalRevenueOfEmployeeDTO,
                                 OrderTotalPriceDTO, OrderListDTO, OrderDTO, ProductsPopularityDTO,
                                 ProductPopularityDTO, ProductListDTO, ProductDTO, EmployeeListDTO, IsActiveEmployeeDTO,
                                 EmployeeDTO, OrderItemDTO, WorkCardDTO, PositionTotalSalaryDTO, PositionListDTO,
                                 PositionDTO)
from src.application.interfaces import (IOrderDTOMapper, IProductDTOMapper, IPositionDTOMapper, IEmployeeDTOMapper,
                                        IOrderItemDTOMapper, IWorkCardDTOMapper)


class OrderDTOMapper(IOrderDTOMapper):
    def to_dto(self, order: Order) -> OrderDTO:
        return OrderDTO(
            order.id,
            order.created_at,
            order.status,
            order.employee_id,
            order.order_item_ids,
        )

    def from_dto(self, order_dto: OrderDTO) -> Order:
        return Order(
            order_dto.order_id,
            order_dto.created_at,
            order_dto.status,
            order_dto.order_item_ids,
            order_dto.employee_id,
        )

    def to_list_dto(self, orders: list[Order]) -> OrderListDTO:
        return OrderListDTO(
            [self.to_dto(order) for order in orders],
        )

    def to_order_total_price_dto(self, order_id: int, total_price: float) -> OrderTotalPriceDTO:
        return OrderTotalPriceDTO(
            order_id,
            total_price
        )

    def to_order_total_revenue_of_employee_dto(self, employee_id: int,
                                               revenue: float) -> OrderTotalRevenueOfEmployeeDTO:
        return OrderTotalRevenueOfEmployeeDTO(
            employee_id,
            revenue
        )

    def to_order_total_revenue_of_employees_list_dto(self, employees_revenues: list[
        tuple[int, float]]) -> OrderTotalRevenueOfEmployeesListDTO:
        return OrderTotalRevenueOfEmployeesListDTO(
            [self.to_order_total_revenue_of_employee_dto(*employee_revenue) for employee_revenue in employees_revenues]
        )


class ProductDTOMapper(IProductDTOMapper):
    def to_dto(self, product: Product) -> ProductDTO:
        return ProductDTO(
            product.id,
            product.name,
            product.price
        )

    def from_dto(self, product_dto: ProductDTO) -> Product:
        return Product(
            product_dto.product_id,
            product_dto.name,
            product_dto.price
        )

    def to_list_dto(self, products: list[Product]) -> ProductListDTO:
        return ProductListDTO(
            [self.to_dto(product) for product in products]
        )

    def to_product_popularity_dto(self, product_id: int, share_of_total_sales: float) -> ProductPopularityDTO:
        return ProductPopularityDTO(
            product_id,
            share_of_total_sales
        )

    def to_products_popularity_dto(self, products_popularity: list[tuple[int, float]]) -> ProductsPopularityDTO:
        return ProductsPopularityDTO(
            [ProductPopularityDTO(*product_popularity) for product_popularity in products_popularity]
        )


class EmployeeDTOMapper(IEmployeeDTOMapper):
    def to_dto(self, employee: Employee) -> EmployeeDTO:
        return EmployeeDTO(
            employee.id,
            employee.fullname,
            employee.position_id,
            employee.work_card_id
        )

    def from_dto(self, employee_dto: EmployeeDTO) -> Employee:
        return Employee(
            employee_dto.employee_id,
            employee_dto.fullname,
            employee_dto.position_id,
            employee_dto.work_card_id
        )

    def is_active_dto(self, is_fired: bool, employee_id: int) -> IsActiveEmployeeDTO:
        return IsActiveEmployeeDTO(
            employee_id,
            is_fired
        )

    def to_list_dto(self, employees: list[Employee]) -> EmployeeListDTO:
        return EmployeeListDTO(
            [self.to_dto(employee) for employee in employees]
        )


class OrderItemDTOMapper(IOrderItemDTOMapper):
    def to_dto(self, order_item: OrderItem) -> OrderItemDTO:
        return OrderItemDTO(
            order_item.id,
            order_item.product_id,
            order_item.quantity,
        )

    def from_dto(self, order_item_dto: OrderItemDTO) -> OrderItem:
        return OrderItem(
            order_item_dto.order_item_id,
            order_item_dto.product_id,
            order_item_dto.quantity
        )


class WorkCardDTOMapper(IWorkCardDTOMapper):
    def to_dto(self, work_card: WorkCard) -> WorkCardDTO:
            return WorkCardDTO(
                work_card.id,
                work_card.card_number,
                work_card.issued_at,
                work_card.is_active,
                work_card.employee_id
            )

    def from_dto(self, work_card_dto: WorkCardDTO) -> WorkCard:
        return WorkCard(
            work_card_dto.work_card_id,
            work_card_dto.card_number,
            work_card_dto.issued_at,
            work_card_dto.is_active,
            work_card_dto.employee_id
        )


class PositionDTOMapper(IPositionDTOMapper):
    def to_dto(self, position: Position) -> PositionDTO:
        return PositionDTO(
            position.id,
            position.title,
            position.salary
        )

    def from_dto(self, position_dto: PositionDTO) -> Position:
        return Position(
            position_dto.position_id,
            position_dto.title,
            position_dto.salary
        )

    def to_list_dto(self, positions: list[Position]) -> PositionListDTO:
        return PositionListDTO(
            [self.to_dto(position) for position in positions]
        )

    def to_position_total_salary_dto(self, position_id: int, total_salary: float) -> PositionTotalSalaryDTO:
        return PositionTotalSalaryDTO(
            position_id,
            total_salary
        )

