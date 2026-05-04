__all__ = ["router"]
from typing import Annotated

from dependency_injector.wiring import inject, Provide

from fastapi import APIRouter, Request, status, Depends
from fastapi.responses import JSONResponse

from pydantic_core import ValidationError

from src.container import Container
from src.application import WorkCardDTO, IWorkCardService
from src.domain import EntityNotFoundError
from src.presentation.auxilary_functions import request_json_to_pydantic_json_format, validation_error_to_error_list

router: APIRouter = APIRouter()

@router.post("/work-card")
@inject
async def create_work_card(request: Request,
                           work_card_service: Annotated[IWorkCardService, Depends(Provide[Container.work_card_service])]
                           ) -> JSONResponse:
    try:
        work_card: WorkCardDTO = WorkCardDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages":validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    await work_card_service.create_work_card(work_card)
    return JSONResponse(
        content={"messages": ["Карта сотрудника успешно создана"]},
        status_code=status.HTTP_201_CREATED
    )

@router.patch("/work-card/{work_card_id}")
@inject
async def update_work_card(request: Request, work_card_id: int,
                           work_card_service: Annotated[IWorkCardService, Depends(Provide[Container.work_card_service])]
                           ) -> JSONResponse:
    try:
        work_card: WorkCardDTO = WorkCardDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages": validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    work_card.work_card_id = work_card_id
    await work_card_service.update_work_card(work_card)
    return JSONResponse(
        content={"messages":["Карта сотрудника была успешно обновлена"]},
        status_code=status.HTTP_200_OK
    )

@router.delete("/work-card/{work_card_id}")
@inject
async def delete_work_card(work_card_id: int,
                           work_card_service: Annotated[IWorkCardService, Depends(Provide[Container.work_card_service])]
                           ) -> JSONResponse:
    try:
        await work_card_service.delete_work_card_by_id(work_card_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]}
        )
    return JSONResponse(
        content={"messages":["Карта сотрудника была успешно удалена"]},
        status_code=status.HTTP_200_OK
    )

@router.get("/work-card/{work_card_id}")
@inject
async def get_work_card_by_id(work_card_id: int,
                              work_card_service: Annotated[
                                  IWorkCardService,
                                  Depends(Provide[Container.work_card_service])
                              ]) -> JSONResponse:
    try:
        work_card: WorkCardDTO = await work_card_service.get_work_card_by_id(work_card_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages":[err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=work_card.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/work-card/card-number/{card_number}")
@inject
async def get_work_card_by_card_number(card_number: str,
                                       work_card_service: Annotated[
                                           IWorkCardService, Depends(Provide[Container.work_card_service])
                                       ]) -> JSONResponse:
    try:
        work_card: WorkCardDTO = await work_card_service.get_work_card_by_card_number(card_number)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages":[err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=work_card.model_dump(),
        status_code=status.HTTP_200_OK
    )
