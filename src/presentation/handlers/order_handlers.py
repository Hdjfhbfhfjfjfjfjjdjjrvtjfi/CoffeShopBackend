__all__ = ["router"]
from typing import Annotated

from dependency_injector.wiring import inject, Provide

from fastapi import APIRouter, Request, status, Depends
from fastapi.responses import JSONResponse

from pydantic_core import ValidationError

from src.container import Container
from src.application import (OrderDTO, OrderListDTO, OrderTotalPriceDTO,
                             OrderTotalRevenueOfEmployeeDTO, OrderTotalRevenueOfEmployeesListDTO,
                             IOrderService)
from src.domain import EntityNotFoundError, EntitySaveError, EntityCreationError
from src.presentation.auxilary_functions import request_json_to_pydantic_json_format, validation_error_to_error_list

router: APIRouter = APIRouter()

@router.post("/order")
@inject
async def create_order(request: Request,
                       order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                       ) -> JSONResponse:
    try:
        order: OrderDTO = OrderDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages": validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    try:
        await order_service.create_order(order)
    except EntitySaveError | EntityCreationError as err:
        return JSONResponse(
            content={"messages": [err.message]},
            status_code=status.HTTP_400_BAD_REQUEST
        )

    return JSONResponse(
        content={"messages" : ["Заказ успешно создан"]},
        status_code=status.HTTP_201_CREATED
    )

@router.patch("/order/{order_id}")
@inject
async def update_order(request: Request, order_id: int,
                       order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                       ) -> JSONResponse:
    try:
        order: OrderDTO = OrderDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages": validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    order.order_id = order_id
    await order_service.update_order(order)
    return JSONResponse(
        content={"messages" : ["Заказ успешно обновлен"]},
        status_code=status.HTTP_200_OK
    )

@router.delete("/order/{order_id}")
@inject
async def delete_order(order_id: int,
                       order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                       ) -> JSONResponse:
    try:
        await order_service.delete_order_by_id(order_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]}
        )
    return JSONResponse(
        content={"messages": ["Заказ был успешно удален"]},
        status_code=status.HTTP_200_OK
    )

@router.get("/order/all")
@inject
async def get_all_orders(order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                         ) -> JSONResponse:
    orders: OrderListDTO = await order_service.get_all_orders()
    return JSONResponse(
        content=orders.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/order/{order_id}")
@inject
async def get_order_by_id(order_id: int,
                          order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                          ) -> JSONResponse:
    try:
        order: OrderDTO = await order_service.get_order_by_id(order_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages": [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=order.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/order/total-price/{order_id}")
@inject
async def get_order_total_price_by_order_id(order_id: int,
                                            order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                                            ) -> JSONResponse:
    try:
        total_price: OrderTotalPriceDTO = await order_service.get_order_total_price_by_order_id(order_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages": [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=total_price.model_dump(),
        status_code=status.HTTP_200_OK
    )
#
@router.get("/order/revenue/employee/{employee_id}")
@inject
async def get_revenue_of_employee_by_employee_id(employee_id: int,
                                                 order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                                                 ) -> JSONResponse:
    revenue: OrderTotalRevenueOfEmployeeDTO = await order_service.get_revenue_of_employee_by_employee_id(employee_id)
    return JSONResponse(
        content=revenue.model_dump(),
        status_code=status.HTTP_200_OK
    )
#
@router.get("/order/revenue/all-employees")
@inject
async def get_revenue_of_employees(order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                                   ) -> JSONResponse:
    revenues: OrderTotalRevenueOfEmployeesListDTO = await order_service.get_revenue_of_employees()
    return JSONResponse(
        content=revenues.model_dump(),
        status_code=status.HTTP_200_OK
    )
