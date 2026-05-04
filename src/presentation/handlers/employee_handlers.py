__all__ = ["router"]
from typing import Annotated

from dependency_injector.wiring import inject, Provide

from fastapi import APIRouter, Request, status, Depends
from fastapi.responses import JSONResponse

from pydantic_core import ValidationError

from src.presentation.auxilary_functions import request_json_to_pydantic_json_format, validation_error_to_error_list
from src.container import Container
from src.application import IEmployeeService, EmployeeListDTO, EmployeeDTO, IsActiveEmployeeDTO, IOrderService, \
    OrderTotalRevenueOfEmployeeDTO, OrderTotalRevenueOfEmployeesListDTO
from src.domain import EntityNotFoundError, EntitySaveError

router = APIRouter()

@router.post("/employee")
@inject
async def create_employee(request: Request,
                          employee_service: Annotated[IEmployeeService, Depends(Provide[Container.employee_service])]
                          ) -> JSONResponse:
    try:
        employee: EmployeeDTO = EmployeeDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages":validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    try:
        await employee_service.create_employee(employee)
    except EntitySaveError as err:
        return JSONResponse(
            content={"messages": [err.message]},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    return JSONResponse(
        content={"messages" : ["Сотрудник успешно создан"]},
        status_code=status.HTTP_201_CREATED
    )

@router.patch("/employee/{employee_id}")
@inject
async def update_employee(request: Request, employee_id: int,
                          employee_service: Annotated[IEmployeeService, Depends(Provide[Container.employee_service])]
                          ) -> JSONResponse:
    try:
        employee: EmployeeDTO = EmployeeDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages":validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    employee.employee_id = employee_id
    employee = await employee_service.update_employee(employee)
    return JSONResponse(
        content={"messages" : ["Сотрудник успешно обновлен"]},
        status_code=status.HTTP_200_OK
    )

@router.delete("/employee/{employee_id}")
@inject
async def delete_employee(employee_id: int,
                          employee_service: Annotated[IEmployeeService, Depends(Provide[Container.employee_service])]
                          ) -> JSONResponse:
    try:
        await employee_service.delete_employee_by_id(employee_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content={"messages":["Сотрудник был успешно удален"]},
        status_code=status.HTTP_200_OK
    )

@router.get("/employee/all")
@inject
async def get_all_employees(employee_service: Annotated[IEmployeeService, Depends(Provide[Container.employee_service])]
                            ) -> JSONResponse:
    employees: EmployeeListDTO = await employee_service.get_all_employees()
    return JSONResponse(
        content=employees.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/employee/{employee_id}")
@inject
async def get_employee_by_id(employee_id: int,
                             employee_service: Annotated[IEmployeeService, Depends(Provide[Container.employee_service])]
                             ) -> JSONResponse:
    try:
        employee: EmployeeDTO = await employee_service.get_employee_by_id(employee_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages":[err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=employee.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/employee/all/{position_id}")
@inject
async def get_all_employees_by_position_id(position_id: int,
                                           employee_service: Annotated[
                                               IEmployeeService,
                                               Depends(Provide[Container.employee_service])
                                           ]) -> JSONResponse:
    employees: EmployeeListDTO = await employee_service.get_all_employees_by_position_id(position_id)
    return JSONResponse(
        content=employees.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/employee/is-active/{employee_id}")
@inject
async def get_employee_is_active(employee_id: int,
                                 employee_service: Annotated[
                                     IEmployeeService,
                                     Depends(Provide[Container.employee_service])
                                 ]) -> JSONResponse:
    try:
        employee_is_active: IsActiveEmployeeDTO = await employee_service.is_employee_active(employee_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages":[err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=employee_is_active.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/employee/revenue/{employee_id}")
@inject
async def get_revenue_of_employee_by_employee_id(employee_id: int,
                                                 order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                                                 ) -> JSONResponse:
    revenue: OrderTotalRevenueOfEmployeeDTO = await order_service.get_revenue_of_employee_by_employee_id(employee_id)
    return JSONResponse(
        content=revenue.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/employee/revenue/all")
@inject
async def get_revenue_of_employees(order_service: Annotated[IOrderService, Depends(Provide[Container.order_service])]
                                   ) -> JSONResponse:
    revenues: OrderTotalRevenueOfEmployeesListDTO = await order_service.get_revenue_of_employees()
    return JSONResponse(
        content=revenues.model_dump(),
        status_code=status.HTTP_200_OK
    )

