__all__ = ["PositionRepository", "ProductRepository", "EmployeeRepository", "OrderRepository", "OrderItemRepository",
           "WorkCardRepository"]
from datetime import datetime

from tortoise.exceptions import DoesNotExist

from src.domain import Position, WorkCard, Product, OrderItem, Employee, Order, EntityCreationError
from src.application import (IOrderRepository, IOrderItemRepository, IProductRepository, IEmployeeRepository,
                             IWorkCardRepository, IPositionRepository)
from src.infrastructure.interfaces import (IPositionModelMapper, IEmployeeModelMapper, IWorkCardModelMapper,
                                           IProductModelMapper, IOrderItemModelMapper, IOrderModelMapper)
from src.infrastructure.persistence.models import (PositionModel, EmployeeModel, WorkCardModel, OrderItemModel,
                                                   OrderModel, ProductModel)


class PositionRepository(IPositionRepository):
    def __init__(self, position_context: type[PositionModel], mapper: IPositionModelMapper) -> None:
        self.position_context: type[PositionModel] = position_context
        self.mapper: IPositionModelMapper = mapper

    async def create_position(self, position: Position) -> Position:
            return await self.mapper.to_entity(
                await self.position_context.create(
                    title=position.title,
                    salary=position.salary,
                )
            )

    async def get_position_by_id(self, position_id: int) -> Position:
        return await self.mapper.to_entity(
            await self.position_context.get(
                id=position_id
            )
        )

    async def delete_position_by_id(self, position_id: int) -> None:
        position: PositionModel = await self.position_context.get(id=position_id)
        await position.employees.clear()
        await position.save()
        await position.delete()

    async def get_all_positions(self) -> list[Position]:
        return await self.mapper.to_entity_list(
            await self.position_context.all()
        )

    async def update_position(self, position: Position) -> Position:
        position_model: PositionModel = await self.position_context.get(
            id=position.id
        )
        position_model.title = position.title
        position_model.salary = position.salary
        await position_model.save()
        return await self.mapper.to_entity(
            position_model
        )

class EmployeeRepository(IEmployeeRepository):
    def __init__(self, employee_context: type[EmployeeModel], position_context: type[PositionModel],
                 work_card_context: type[WorkCardModel], mapper: IEmployeeModelMapper) -> None:
        self.employee_context: type[EmployeeModel] = employee_context
        self.position_context: type[PositionModel] = position_context
        self.work_card_context: type[WorkCardModel] = work_card_context
        self.mapper: IEmployeeModelMapper = mapper

    async def update_employee(self, employee: Employee) -> Employee:
        employee_model: EmployeeModel = await self.employee_context.get(
            id=employee.id
        )
        employee_model.fullname = employee.fullname
        await employee_model.position.clear()
        await employee_model.position.add(
            await self.position_context.get(
                id=employee.position_id
            )
        )
        await employee_model.save()
        return await self.mapper.to_entity(
            employee_model
        )

    async def create_employee(self, employee: Employee) -> Employee:
        work_card: WorkCardModel = await self.work_card_context.get(
            id=employee.work_card_id
        )
        position: PositionModel = await self.position_context.get(
            id=employee.position_id
        )
        employee_model: EmployeeModel = await self.employee_context.create(
            fullname=employee.fullname,
            work_card=work_card
        )
        await employee_model.position.add(
            position
        )
        await employee_model.save()
        return await self.mapper.to_entity(
            employee_model
        )

    async def delete_employee_by_id(self, employee_id: int) -> None:
        employee: EmployeeModel = await self.employee_context.get(
            id=employee_id
        )
        work_card: WorkCardModel = await employee.work_card
        await employee.position.clear()
        await employee.save()
        await employee.delete()
        if work_card is not None:
            await work_card.delete()


    async def get_all_employees(self) -> list[Employee]:
        return await self.mapper.to_entity_list(
            await self.employee_context.all()
        )

    async def get_employee_count_by_position_id(self, position_id: int) -> int:
        return await self.employee_context.filter(
            position__id=position_id
        ).count()

    async def get_all_employees_by_position_id(self, position_id: int) -> list[Employee]:
        return await self.mapper.to_entity_list(
            await self.employee_context.filter(
                position__id=position_id
            )
        )

    async def get_employee_by_id(self, employee_id: int) -> Employee:
        return await self.mapper.to_entity(
            await self.employee_context.get(
                id=employee_id
            )
        )

    async def is_employee_active_by_id(self, employee_id: int) -> bool:
        return (await self.work_card_context.get(
            employee__id=employee_id
        )).is_active

class WorkCardRepository(IWorkCardRepository):
    def __init__(self, work_card_context: type[WorkCardModel], mapper: IWorkCardModelMapper):
        self.work_card_context: type[WorkCardModel] = work_card_context
        self.mapper: IWorkCardModelMapper = mapper

    async def update_work_card(self, work_card: WorkCard) -> WorkCard:
        work_card_model: WorkCardModel = await self.work_card_context.get(id=work_card.id)
        work_card_model.card_number = work_card.card_number
        work_card_model.is_active = work_card.is_active
        work_card_model.issued_at = work_card.issued_at
        await work_card_model.save()
        return await self.mapper.to_entity(
            work_card_model
        )

    async def create_work_card(self, work_card: WorkCard) -> WorkCard:
        return await self.mapper.to_entity(
            await self.work_card_context.create(
                card_number=work_card.card_number,
                is_active=work_card.is_active,
                issued_at=datetime.now()
            )
        )

    async def delete_work_card_by_id(self, work_card_id: int) -> None:
        work_card: WorkCardModel = await self.work_card_context.get(id=work_card_id)
        await work_card.delete()

    async def get_work_card_by_id(self, work_card_id: int) -> WorkCard:
        return await self.mapper.to_entity(
            await self.work_card_context.get(
                id=work_card_id
            )
        )

    async def get_work_card_by_card_number(self, card_number: str) -> WorkCard:
        return await self.mapper.to_entity(
            await self.work_card_context.get(
                card_number=card_number
            )
        )

class ProductRepository(IProductRepository):
    def __init__(self, product_context: type[ProductModel], mapper: IProductModelMapper):
        self.product_context: type[ProductModel] = product_context
        self.mapper: IProductModelMapper = mapper

    async def create_product(self, product: Product) -> Product:
        return await self.mapper.to_entity(
            await self.product_context.create(
                price=product.price,
                name=product.name
            )
        )

    async def update_product(self, product: Product) -> Product:
        product_model: ProductModel = await self.product_context.get(
            id=product.id
        )
        product_model.price = product.price
        product_model.name = product.name
        await product_model.save()
        return await self.mapper.to_entity(
            product_model
        )

    async def delete_product_by_id(self, product_id: int) -> None:
        product: ProductModel = await self.product_context.get(id=product_id)
        for order_item in await product.order_items:
            await order_item.product.clear()
            await order_item.delete()
        await product.save()
        await product.delete()

    async def get_product_by_id(self, product_id: int) -> Product:
        return await self.mapper.to_entity(
            await self.product_context.get(
                id=product_id
            )
        )

    async def get_all_products(self) -> list[Product]:
        return await self.mapper.to_entity_list(
            await self.product_context.all()
        )

class OrderItemRepository(IOrderItemRepository):
    def __init__(self, order_item_context: type[OrderItemModel], product_context: type[ProductModel],
                 mapper: IOrderItemModelMapper) -> None:
        self.order_item_context: type[OrderItemModel] = order_item_context
        self.product_context: type[ProductModel] = product_context
        self.mapper: IOrderItemModelMapper = mapper

    async def create_order_item(self, order_item: OrderItem) -> OrderItem:
        order_item_model: OrderItemModel = await self.order_item_context(
            quantity=order_item.quantity
        )
        product: ProductModel = await self.product_context.get(
            id=order_item.product_id
        )
        await order_item_model.save()
        await order_item_model.product.add(
            product
        )
        await order_item_model.save()
        return await self.mapper.to_entity(
            order_item_model
        )

    async def get_order_item_by_quantity_and_product_id(self, quantity: int, product_id) -> OrderItem:
        return await self.mapper.to_entity(
            await self.order_item_context.get(
                quantity=quantity,
                product__id=product_id
            )
        )

    async def get_order_item_by_id(self, order_item_id: int) -> OrderItem:
        return await self.mapper.to_entity(
            await self.order_item_context.get(
                id=order_item_id
            )
        )

class OrderRepository(IOrderRepository):
    def __init__(self, order_context: type[OrderModel], employee_context: type[EmployeeModel],
        order_item_context: type[OrderItemModel], mapper: IOrderModelMapper) -> None:
        self.order_context: type[OrderModel] = order_context
        self.employee_context: type[EmployeeModel] = employee_context
        self.order_item_context: type[OrderItemModel] = order_item_context
        self.mapper: IOrderModelMapper = mapper

    async def create_order(self, order: Order) -> Order:
        employee: EmployeeModel = await self.employee_context.get(
            id=order.employee_id
        )
        employee_work_card: WorkCardModel = await employee.work_card
        if employee_work_card is None or not employee_work_card.is_active:
            raise EntityCreationError("Сотрудник не находится на работе")
        order_items: list[OrderItemModel] = [await self.order_item_context.get(id=order_item_id)
                                             for order_item_id in order.order_item_ids]
        order_model: OrderModel = await self.order_context.create(
            created_at=order.created_at,
            status=order.status
        )
        await order_model.employee.add(
            employee
        )
        await order_model.order_items.add(
            *order_items
        )
        await order_model.save()
        return await self.mapper.to_entity(
            order_model
        )

    async def delete_order_by_id(self, order_id: int) -> None:
        order: OrderModel = await self.order_context.get(id=order_id)
        await order.order_items.clear()
        await order.employee.clear()
        await order.save()
        await order.delete()

    async def get_order_by_id(self, order_id: int) -> Order:
        return await self.mapper.to_entity(
            await self.order_context.get(
                id=order_id
            )
        )

    async def update_order(self, order: Order) -> Order:
        order_model: OrderModel = await self.order_context.get(
            id=order.id
        )
        order_model.created_at = order.created_at
        order_model.status = order.status
        await order_model.employee.clear()
        await order_model.employee.add(
            await self.employee_context.get(
                id=order.employee_id
            )
        )
        await order_model.order_items.clear()
        await order_model.order_items.add(
            *[await self.order_item_context.get(id=order_item_id) for order_item_id in order.order_item_ids]
        )
        await order_model.save()
        return await self.mapper.to_entity(
            order_model
        )

    async def get_order_count(self) -> int:
        return await self.order_context.filter().count()

    async def get_all_orders(self) -> list[Order]:
        return await self.mapper.to_entity_list(
            await self.order_context.all()
        )

    async def get_count_of_orders_containing_product_by_product_id(self, product_id: int) -> int:
        return await self.order_context.filter(order_items__product__id=product_id).count()

    async def get_orders_of_employee_by_employee_id(self, employee_id: int) -> list[Order]:
        return await self.mapper.to_entity_list(
            await self.order_context.filter(employee__id=employee_id).all()
        )
