__all__ = ["router"]
from typing import Annotated

from dependency_injector.wiring import inject, Provide

from fastapi import APIRouter, Depends, status, Request
from fastapi.responses import JSONResponse
from pydantic_core import ValidationError

from src.container import Container
from src.application import OrderItemDTO, IOrderItemService
from src.domain import EntityNotFoundError, EntitySaveError
from src.presentation.auxilary_functions import request_json_to_pydantic_json_format, validation_error_to_error_list

router: APIRouter = APIRouter()

@router.post("/order-item")
@inject
async def create_order_item(request: Request,
                            order_item_service: Annotated[
                                IOrderItemService,
                                Depends(Provide[Container.order_item_service])
                            ]) -> JSONResponse:
    try:
        order_item: OrderItemDTO = OrderItemDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages" : validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    try:
        await order_item_service.create_order_item(order_item)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    except EntitySaveError as err:
        return JSONResponse(
            content={"messages" : [err.message]},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    return JSONResponse(
        content={"messages" : ["Элемент заказа успешно создан"]},
        status_code=status.HTTP_201_CREATED
    )

@router.get("/order-item/{order_item_id}")
@inject
async def get_order_item_by_id(order_item_id: int,
                               order_item_service: Annotated[
                                   IOrderItemService,
                                   Depends(Provide[Container.order_item_service])
                               ]) -> JSONResponse:
    try:
        order_item: OrderItemDTO = await order_item_service.get_order_item_by_id(order_item_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=order_item.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/order-item/quantity/{quantity}/product/{product_id}")
@inject
async def get_order_item_by_quantity_and_product_id(quantity: int, product_id: int,
                                                    order_item_service: Annotated[
                                                        IOrderItemService,
                                                        Depends(Provide[Container.order_item_service])
                                                    ]) -> JSONResponse:
    try:
        order_item: OrderItemDTO = await order_item_service.get_order_item_by_quantity_and_product_id(
            quantity,
            product_id
        )
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=order_item.model_dump(),
        status_code=status.HTTP_200_OK
    )