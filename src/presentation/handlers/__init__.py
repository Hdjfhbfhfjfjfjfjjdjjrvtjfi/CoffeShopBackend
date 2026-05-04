__all__ = ["routers"]
from fastapi import APIRouter

from .position_handlers import router as position_router
from .employee_handlers import router as employee_router
from .work_card_handlers import router as work_card_router
from .product_handlers import router as product_router
from .order_item_handlers import router as order_item_router
from .order_handlers import router as order_router

routers: list[APIRouter] = [position_router, employee_router, work_card_router, product_router, order_item_router,
                            order_router]