__all__ = ["router"]
from typing import Annotated

from dependency_injector.wiring import inject, Provide

from fastapi import APIRouter, status, Depends, Request
from fastapi.responses import JSONResponse

from pydantic_core import ValidationError

from src.domain import EntityNotFoundError
from src.application import PositionDTO, PositionListDTO, PositionTotalSalaryDTO, IPositionService
from src.container import Container
from src.presentation.auxilary_functions import validation_error_to_error_list, request_json_to_pydantic_json_format

router = APIRouter()

@router.get("/position/all")
@inject
async def get_positions(position_service: Annotated[IPositionService, Depends(Provide[Container.position_service])]
                                ) -> JSONResponse:
    positions: PositionListDTO = await position_service.get_all_positions()
    return JSONResponse(
        content=positions.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.post("/position")
@inject
async def create_position(request: Request,
                          position_service: Annotated[IPositionService, Depends(Provide[Container.position_service])]
                          ) -> JSONResponse:
    try:
        position: PositionDTO = PositionDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages": validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    await position_service.create_position(position)
    return JSONResponse(
        content={"messages" : ["Должность успешно создана"]},
        status_code=status.HTTP_201_CREATED
    )

@router.get("/position/{position_id}")
@inject
async def get_position_by_id(position_id: int,
                             position_service: Annotated[IPositionService, Depends(Provide[Container.position_service])]
                             ) -> JSONResponse:
    try:
        position: PositionDTO = await position_service.get_position_by_id(position_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=position.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.patch("/position/{position_id}")
@inject
async def update_position(request: Request, position_id: int,
                          position_service: Annotated[IPositionService, Depends(Provide[Container.position_service])]
                          ) -> JSONResponse:
    try:
        position: PositionDTO = PositionDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages" : validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    position.position_id = position_id
    await position_service.update_position(position)
    return JSONResponse(
        content={"messages" : ["Должность успешно создана"]},
        status_code=status.HTTP_200_OK
    )

@router.delete("/position/{position_id}")
@inject
async def delete_position(position_id: int,
                          position_service: Annotated[IPositionService, Depends(Provide[Container.position_service])]
                          ) -> JSONResponse:
    try:
        await position_service.delete_position_by_id(position_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]}
        )
    return JSONResponse(
        content={"messages" : ["Должность была успешно удалена"]},
        status_code=status.HTTP_200_OK
    )

@router.get("/position/total-salary/{position_id}")
@inject
async def get_position_total_salary_by_position_id(position_id: int,
                                                   position_service:Annotated[
                                                       IPositionService,
                                                       Depends(Provide[Container.position_service])
                                                   ]) -> JSONResponse:
    try:
        position_total_salary: PositionTotalSalaryDTO = await position_service.get_position_total_salary(
            position_id
        )
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=position_total_salary.model_dump(),
        status_code=status.HTTP_200_OK
    )