__all__ = ["router"]
from typing import Annotated

from dependency_injector.wiring import inject, Provide

from fastapi import APIRouter, Request, status, Depends
from fastapi.responses import JSONResponse

from pydantic_core import ValidationError
from starlette.status import HTTP_404_NOT_FOUND

from src.container import Container
from src.application import ProductDTO, ProductListDTO, ProductsPopularityDTO, IProductService
from src.domain import EntityNotFoundError
from src.presentation.auxilary_functions import request_json_to_pydantic_json_format, validation_error_to_error_list

router: APIRouter = APIRouter()

@router.post("/product")
@inject
async def create_product(request: Request,
                         product_service: Annotated[IProductService, Depends(Provide[Container.product_service])]
                         ) -> JSONResponse:
    try:
        product: ProductDTO = ProductDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages": validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    await product_service.create_product(product)
    return JSONResponse(
        content={"messages": ["Товар был успешно создан"]},
        status_code=status.HTTP_201_CREATED
    )

@router.patch("/product/{product_id}")
@inject
async def update_product(request: Request, product_id: int,
                         product_service: Annotated[IProductService, Depends(Provide[Container.product_service])]
                         ) -> JSONResponse:
    try:
        product: ProductDTO = ProductDTO.model_validate_json(
            request_json_to_pydantic_json_format(await request.json())
        )
    except ValidationError as err:
        return JSONResponse(
            content={"messages": validation_error_to_error_list(err)},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    product.product_id = product_id
    await product_service.update_product(product)
    return JSONResponse(
        content={"messages": ["Товар был успешно обновлен"]},
        status_code=status.HTTP_200_OK
    )

@router.delete("/product/{product_id}")
@inject
async def delete_product(product_id: int,
                         product_service: Annotated[IProductService, Depends(Provide[Container.product_service])]
                         ) -> JSONResponse:
    try:
        await product_service.delete_product_by_id(product_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages" : [err.message]},
            status_code=HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content={"messages": ["Товар был успешно удален"]},
        status_code=status.HTTP_200_OK
    )

@router.get("/product/all")
@inject
async def get_all_products(product_service: Annotated[IProductService, Depends(Provide[Container.product_service])]
                           ) -> JSONResponse:
    products: ProductListDTO = await product_service.get_all_products()
    return JSONResponse(
        content=products.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/product/popularity")
@inject
async def get_products_popularity(product_service: Annotated[
        IProductService,
        Depends(Provide[Container.product_service])
    ]) -> JSONResponse:
    popularity: ProductsPopularityDTO = await product_service.get_products_popularity()
    return JSONResponse(
        content=popularity.model_dump(),
        status_code=status.HTTP_200_OK
    )

@router.get("/product/{product_id}")
@inject
async def get_product_by_id(product_id: int,
                            product_service: Annotated[IProductService, Depends(Provide[Container.product_service])]
                            ) -> JSONResponse:
    try:
        product: ProductDTO = await product_service.get_product_by_id(product_id)
    except EntityNotFoundError as err:
        return JSONResponse(
            content={"messages": [err.message]},
            status_code=status.HTTP_404_NOT_FOUND
        )
    return JSONResponse(
        content=product.model_dump(),
        status_code=status.HTTP_200_OK
    )
