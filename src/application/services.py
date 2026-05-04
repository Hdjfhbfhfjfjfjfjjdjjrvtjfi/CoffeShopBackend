__all__ = ["OrderService", "OrderItemService", "PositionService", "EmployeeService", "ProductService",
           "WorkCardService"]
from src.application.exception_handle_decorators import save_exception_handle, get_exception_handle
from src.domain import Order, OrderItem, Product, Employee, EntityNotFoundError
from src.application.dto import (OrderDTO, OrderListDTO, OrderTotalPriceDTO, OrderTotalRevenueOfEmployeeDTO,
                                 OrderTotalRevenueOfEmployeesListDTO, PositionDTO, PositionListDTO,
                                 PositionTotalSalaryDTO, ProductDTO, ProductListDTO, ProductsPopularityDTO,
                                 WorkCardDTO, OrderItemDTO, EmployeeDTO, IsActiveEmployeeDTO, EmployeeListDTO)
from src.application.interfaces import (IOrderRepository, IOrderItemRepository, IProductRepository, IEmployeeRepository,
                                        IWorkCardRepository, IPositionRepository, IOrderItemDTOMapper, IOrderService,
                                        IOrderDTOMapper, IPositionDTOMapper, IWorkCardDTOMapper, IProductDTOMapper,
                                        IEmployeeDTOMapper, IWorkCardService, IProductService, IEmployeeService,
                                        IOrderItemService, IPositionService)

class PositionService(IPositionService):
    def __init__(self, position_repository: IPositionRepository, employee_repository: IEmployeeRepository,
                 mapper: IPositionDTOMapper) -> None:
        self.position_repository: IPositionRepository = position_repository
        self.employee_repository: IEmployeeRepository = employee_repository
        self.mapper: IPositionDTOMapper = mapper

    @save_exception_handle("Некоторые поля должности не заполнены",
                           "")
    async def create_position(self, position: PositionDTO) -> PositionDTO:
        return self.mapper.to_dto(
            await self.position_repository.create_position(
                self.mapper.from_dto(
                    position
                )
            )
        )

    @save_exception_handle("Некоторые поля должности не заполнены",
                           "")
    @get_exception_handle("",
                          "Не найдено должности с таким ID")
    async def update_position(self, position: PositionDTO) -> PositionDTO:
        return self.mapper.to_dto(
            await self.position_repository.update_position(
                self.mapper.from_dto(
                    position
                )
            )
        )
    @get_exception_handle("",
                          "Не найдено должности с таким ID")
    async def delete_position_by_id(self, position_id: int) -> None:
        await self.position_repository.delete_position_by_id(
            position_id
        )

    async def get_all_positions(self) -> PositionListDTO:
        return self.mapper.to_list_dto(
            await self.position_repository.get_all_positions()
        )

    @get_exception_handle("",
                          "Не найдено должности с таким ID")
    async def get_position_by_id(self, position_id: int) -> PositionDTO:
        return self.mapper.to_dto(
            await self.position_repository.get_position_by_id(
                position_id
            )
        )
    @get_exception_handle("",
                          "Не найдено должности с таким ID")
    async def get_position_total_salary(self, position_id: int) -> PositionTotalSalaryDTO:
        position_salary: float = (await self.position_repository.get_position_by_id(position_id)).salary
        employee_count: int = await self.employee_repository.get_employee_count_by_position_id(position_id)
        return self.mapper.to_position_total_salary_dto(
            position_id,
            position_salary * employee_count
        )

class EmployeeService(IEmployeeService):
    def __init__(self, employee_repository: IEmployeeRepository, mapper: IEmployeeDTOMapper) -> None:
        self.employee_repository: IEmployeeRepository = employee_repository
        self.mapper: IEmployeeDTOMapper = mapper

    @save_exception_handle("Некоторые поля сотрудника не заполнены",
                           "Не существует некоторых связанных объектов с переданными id или "
                           "связанне объекты не могут быть привязаны к данному сотруднику")
    @get_exception_handle("",
                          "Не найдено карты сотрудника с таким ID")
    async def create_employee(self, employee: EmployeeDTO) -> EmployeeDTO:
        return self.mapper.to_dto(
            await self.employee_repository.create_employee(
                self.mapper.from_dto(
                    employee
                )
            )
        )

    @save_exception_handle("Некоторые поля сотрудника не заполнены",
                           "Не существует некоторых связанных объектов с переданными id или "
                           "связанне объекты не могут быть привязаны к данному сотруднику")
    @get_exception_handle("",
                          "Не найдено сотрудника с таким ID")
    async def update_employee(self, employee: EmployeeDTO) -> EmployeeDTO:
        return self.mapper.to_dto(
            await self.employee_repository.update_employee(
                self.mapper.from_dto(
                    employee
                )
            )
        )

    @get_exception_handle("",
                          "Не найдено сотрудника с таким ID")
    async def delete_employee_by_id(self, employee_id: int) -> None:
        await self.employee_repository.delete_employee_by_id(
            employee_id
        )

    @get_exception_handle("",
                          "Не найдено сотрудника с таким ID")
    async def get_employee_by_id(self, employee_id: int) -> EmployeeDTO:
        return self.mapper.to_dto(
            await self.employee_repository.get_employee_by_id(
                employee_id
            )
        )

    async def get_all_employees(self) -> EmployeeListDTO:
        return self.mapper.to_list_dto(
            await self.employee_repository.get_all_employees()
        )


    async def get_all_employees_by_position_id(self, position_id: int) -> EmployeeListDTO:
        return self.mapper.to_list_dto(
            await self.employee_repository.get_all_employees_by_position_id(position_id)
        )

    @get_exception_handle("",
                          "Не найдено сотрудника с таким ID")
    async def is_employee_active(self, employee_id: int) -> IsActiveEmployeeDTO:
        return self.mapper.is_active_dto(
            await self.employee_repository.is_employee_active_by_id(
                employee_id
            ),
            employee_id
        )

class WorkCardService(IWorkCardService):
    def __init__(self, work_card_repository: IWorkCardRepository, mapper: IWorkCardDTOMapper) -> None:
        self.work_card_repository: IWorkCardRepository = work_card_repository
        self.mapper: IWorkCardDTOMapper = mapper

    @save_exception_handle("Некоторые поля карты сотрудника не заполнены",
                           "Не существует некоторых связанных объектов с переданными id, или"
                           " связанные объекты не могут быть привязаны к данной карте сотрудника, или нарушено условие "
                           "уникальности одного из полей карты сотрудника")
    async def create_work_card(self, work_card: WorkCardDTO) -> WorkCardDTO:
        return self.mapper.to_dto(
            await self.work_card_repository.create_work_card(
                self.mapper.from_dto(
                    work_card
                )
            )
        )

    @save_exception_handle("Некоторые поля карты сотрудника не заполнены",
                           "Не существует некоторых связанных объектов с переданными id, или"
                           " связанные объекты не могут быть привязаны к данной карте сотрудника, или нарушено условие "
                           "уникальности одного из полей карты сотрудника")
    @get_exception_handle("",
                          "Не найдено карты сотрудника с таким ID")
    async def update_work_card(self, work_card: WorkCardDTO) -> WorkCardDTO:
        return self.mapper.to_dto(
            await self.work_card_repository.update_work_card(
                self.mapper.from_dto(
                    work_card
                )
            )
        )

    @get_exception_handle("",
                          "Не найдено карты сотрудника с таким ID")
    async def delete_work_card_by_id(self, work_card_id: int) -> None:
        await self.work_card_repository.delete_work_card_by_id(
            work_card_id
        )

    @get_exception_handle("",
                          "Не найдено карты сотрудника с таким ID")
    async def get_work_card_by_id(self, work_card_id: int) -> WorkCardDTO:
        return self.mapper.to_dto(
            await self.work_card_repository.get_work_card_by_id(
                work_card_id
            )
        )

    @get_exception_handle("",
                          "Не найдено карты сотрудника с таким номером")
    async def get_work_card_by_card_number(self, card_number: str) -> WorkCardDTO:
        return self.mapper.to_dto(
            await self.work_card_repository.get_work_card_by_card_number(
                card_number
            )
        )

class ProductService(IProductService):
    def __init__(self, product_repository: IProductRepository, order_repository: IOrderRepository,
                 mapper: IProductDTOMapper) -> None:
        self.product_repository: IProductRepository = product_repository
        self.order_repository: IOrderRepository = order_repository
        self.mapper: IProductDTOMapper = mapper

    @save_exception_handle("Некоторые поля карты сотрудника не заполнены",
                           "")
    async def create_product(self, product: ProductDTO) -> ProductDTO:
        return self.mapper.to_dto(
            await self.product_repository.create_product(
                self.mapper.from_dto(product)
            )
        )

    @save_exception_handle("Некоторые поля карты сотрудника не заполнены",
                           "")
    @get_exception_handle("",
                          "Не найдено товара с таким ID")
    async def update_product(self, product: ProductDTO) -> ProductDTO:
        return self.mapper.to_dto(
            await self.product_repository.update_product(
                self.mapper.from_dto(
                    product
                )
            )
        )

    @get_exception_handle("",
                          "Не найдено товара с таким ID")
    async def delete_product_by_id(self, product_id: int) -> None:
        await self.product_repository.delete_product_by_id(
            product_id
        )

    @get_exception_handle("",
                          "Не найдено товара с таким ID")
    async def get_product_by_id(self, product_id: int) -> ProductDTO:
        return self.mapper.to_dto(
            await self.product_repository.get_product_by_id(
                product_id
            )
        )

    async def get_all_products(self) -> ProductListDTO:
        return self.mapper.to_list_dto(
            await self.product_repository.get_all_products()
        )

    async def get_products_popularity(self) -> ProductsPopularityDTO:
        products_popularity: list[tuple[int, float]] = []
        orders_count: int = await self.order_repository.get_order_count()
        all_products: list[Product] = await self.product_repository.get_all_products()
        if orders_count != 0:
            for product in all_products:
                count_of_orders_containing_product: int = \
                    await self.order_repository.get_count_of_orders_containing_product_by_product_id(product.id)
                products_popularity.append(
                    (
                        product.id,
                        (count_of_orders_containing_product / float(orders_count)) * 100
                    )
                )
        else:
            for product in all_products:
                products_popularity.append(
                    (
                        product.id,
                        0
                    )
                )
        return self.mapper.to_products_popularity_dto(products_popularity)

class OrderItemService(IOrderItemService):
    def __init__(self, order_item_repository: IOrderItemRepository, mapper: IOrderItemDTOMapper) -> None:
        self.order_item_repository: IOrderItemRepository = order_item_repository
        self.mapper: IOrderItemDTOMapper = mapper

    @get_exception_handle("",
                          "Не найдено товара с таким ID")
    @save_exception_handle("Некоторые поля элемента заказа не заполнены",
                           "Не существует некоторых связанных объектов с переданными id или "
                           "связанные объекты не могут быть привязаны к данной сущности")
    async def create_order_item(self, order_item: OrderItemDTO) -> OrderItemDTO:
        try:
            order_item = await self.get_order_item_by_quantity_and_product_id(
                order_item.quantity,
                order_item.product_id
            )
        except EntityNotFoundError:
            return self.mapper.to_dto(
                await self.order_item_repository.create_order_item(
                    self.mapper.from_dto(
                        order_item
                    )
                )
            )
        return order_item

    @get_exception_handle("",
                          "Не найдено элемента заказа с таким ID")
    async def get_order_item_by_id(self, order_item_id: int) -> OrderItemDTO:
        return self.mapper.to_dto(
            await self.order_item_repository.get_order_item_by_id(order_item_id)
        )

    @get_exception_handle("",
                          "Не найдено элемента заказа с такими ID товара и количеством товара")
    async def get_order_item_by_quantity_and_product_id(self, quantity: int, product_id: int) -> OrderItemDTO:
        return self.mapper.to_dto(
            await self.order_item_repository.get_order_item_by_quantity_and_product_id(
                quantity,
                product_id
            )
        )

class OrderService(IOrderService):
    def __init__(self, order_repository: IOrderRepository, product_repository: IProductRepository,
                 order_item_repository: IOrderItemRepository, employee_repository: IEmployeeRepository,
                 mapper: IOrderDTOMapper) -> None:
        self.order_repository: IOrderRepository = order_repository
        self.product_repository: IProductRepository = product_repository
        self.order_item_repository: IOrderItemRepository = order_item_repository
        self.employee_repository: IEmployeeRepository = employee_repository
        self.mapper: IOrderDTOMapper = mapper

    @save_exception_handle("Некоторые поля заказа не заполнены",
                           "Не существует некоторых связанных объектов с переданными id или "
                           "связанные объекты не могут быть привязаны к данной сущности")
    async def create_order(self, order: OrderDTO) -> OrderDTO:
        return self.mapper.to_dto(
            await self.order_repository.create_order(
                self.mapper.from_dto(
                    order
                )
            )
        )

    @save_exception_handle("Некоторые поля заказа не заполнены",
                           "Не существует некоторых связанных объектов с переданными id или "
                           "связанные объекты не могут быть привязаны к данной сущности")
    @get_exception_handle("",
                          "Не найдено заказа с таким ID")
    async def update_order(self, order: OrderDTO) -> OrderDTO:
        return self.mapper.to_dto(
            await self.order_repository.update_order(
                self.mapper.from_dto(
                    order
                )
            )
        )
    @get_exception_handle("",
                          "Не найдено заказа с таким ID")
    async def delete_order_by_id(self, order_id: int) -> None:
        await self.order_repository.delete_order_by_id(
            order_id
        )

    @get_exception_handle("",
                          "Не найдено заказа с таким ID")
    async def get_order_by_id(self, order_id: int) -> OrderDTO:
        return self.mapper.to_dto(
            await self.order_repository.get_order_by_id(
                order_id
            )
        )

    async def get_all_orders(self) -> OrderListDTO:
        return self.mapper.to_list_dto(
            await self.order_repository.get_all_orders()
        )

    @get_exception_handle("",
                          "Не найдено заказа с таким ID")
    async def get_order_total_price_by_order_id(self, order_id: int) -> OrderTotalPriceDTO:
        total_price: float = 0
        order: Order = await self.order_repository.get_order_by_id(order_id)
        for order_item_id in order.order_item_ids:
            order_item: OrderItem = await self.order_item_repository.get_order_item_by_id(
                order_item_id
            )
            print(order_item.product_id)
            product: Product = await self.product_repository.get_product_by_id(order_item.product_id)
            total_price += product.price * order_item.quantity
        return self.mapper.to_order_total_price_dto(order_id, total_price)


    @get_exception_handle("",
                          "Не найдено сотрудника с таким ID")
    async def get_revenue_of_employee_by_employee_id(self, employee_id: int) -> OrderTotalRevenueOfEmployeeDTO:
        revenue: float = 0
        orders: list[Order] = await self.order_repository.get_orders_of_employee_by_employee_id(employee_id)
        for order in orders:
            revenue += (await self.get_order_total_price_by_order_id(order.id)).total_price
        return self.mapper.to_order_total_revenue_of_employee_dto(employee_id, revenue)


    async def get_revenue_of_employees(self) -> OrderTotalRevenueOfEmployeesListDTO:
        total_revenues: list[tuple[int, float]] = []
        employees: list[Employee] = await self.employee_repository.get_all_employees()
        for employee in employees:
            total_revenues.append(
                (
                    employee.id,
                    (await self.get_revenue_of_employee_by_employee_id(employee.id)).revenue
                )
            )
        return self.mapper.to_order_total_revenue_of_employees_list_dto(total_revenues)


