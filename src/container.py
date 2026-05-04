__all__ = ["Container"]
from dependency_injector.containers import DeclarativeContainer, WiringConfiguration
from dependency_injector.providers import Factory, Object, Configuration

from src.application import (PositionDTOMapper, EmployeeDTOMapper, ProductDTOMapper, WorkCardDTOMapper,
                             OrderItemDTOMapper, OrderDTOMapper, PositionService, EmployeeService, ProductService,
                             WorkCardService, OrderItemService, OrderService)
from src.infrastructure import (PositionModel, EmployeeModel, ProductModel, WorkCardModel, OrderItemModel,
                                OrderModel, EmployeeModelMapper, PositionModelMapper, WorkCardModelMapper,
                                OrderItemModelMapper, OrderModelMapper, ProductModelMapper, EmployeeRepository,
                                PositionRepository, WorkCardRepository, OrderItemRepository, OrderRepository,
                                ProductRepository, DatabaseInitializer)

class Container(DeclarativeContainer):
    wiring_config = WiringConfiguration(
        packages=["src.presentation"],
        auto_wire=True
    )

    config = Configuration(json_files=["settings.json"])

    database_initializer = Factory(
        DatabaseInitializer,
        db_url=config.database_url
    )

    position_dto_mapper = Factory(
        PositionDTOMapper
    )
    employee_dto_mapper = Factory(
        EmployeeDTOMapper
    )
    product_dto_mapper = Factory(
        ProductDTOMapper
    )
    work_card_dto_mapper = Factory(
        WorkCardDTOMapper
    )
    order_item_dto_mapper = Factory(
        OrderItemDTOMapper
    )
    order_dto_mapper = Factory(
        OrderDTOMapper
    )

    position_model_mapper = Factory(
        PositionModelMapper
    )
    employee_model_mapper = Factory(
        EmployeeModelMapper
    )
    product_model_mapper = Factory(
        ProductModelMapper
    )
    work_card_model_mapper = Factory(
        WorkCardModelMapper
    )
    order_item_model_mapper = Factory(
        OrderItemModelMapper
    )
    order_model_mapper = Factory(
        OrderModelMapper
    )

    position_model = Object(
        PositionModel
    )
    employee_model = Object(
        EmployeeModel
    )
    product_model = Object(
        ProductModel
    )
    work_card_model = Object(
        WorkCardModel
    )
    order_item_model = Object(
        OrderItemModel
    )
    order_model = Object(
        OrderModel
    )

    position_repository = Factory(
        PositionRepository,
        position_context=position_model,
        mapper=position_model_mapper
    )
    employee_repository = Factory(
        EmployeeRepository,
        employee_context=employee_model,
        position_context=position_model,
        work_card_context=work_card_model,
        mapper=employee_model_mapper
    )
    product_repository = Factory(
        ProductRepository,
        product_context=product_model,
        mapper=product_model_mapper
    )
    work_card_repository = Factory(
        WorkCardRepository,
        work_card_context=work_card_model,
        mapper=work_card_model_mapper
    )
    order_repository = Factory(
        OrderRepository,
        order_context=order_model,
        employee_context=employee_model,
        order_item_context=order_item_model,
        mapper=order_model_mapper
    )
    order_item_repository = Factory(
        OrderItemRepository,
        order_item_context=order_item_model,
        product_context=product_model,
        mapper=order_item_model_mapper
    )

    position_service = Factory(
        PositionService,
        position_repository=position_repository,
        employee_repository=employee_repository,
        mapper=position_dto_mapper
    )
    employee_service = Factory(
        EmployeeService,
        employee_repository=employee_repository,
        mapper=employee_dto_mapper
    )
    product_service = Factory(
        ProductService,
        product_repository=product_repository,
        order_repository=order_repository,
        mapper=product_dto_mapper
    )
    work_card_service = Factory(
        WorkCardService,
        work_card_repository=work_card_repository,
        mapper=work_card_dto_mapper
    )
    order_item_service = Factory(
        OrderItemService,
        order_item_repository=order_item_repository,
        mapper=order_item_dto_mapper
    )
    order_service = Factory(
        OrderService,
        order_repository=order_repository,
        product_repository=product_repository,
        order_item_repository=order_item_repository,
        employee_repository=employee_repository,
        mapper=order_dto_mapper

    )
