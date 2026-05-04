__all__ = ["OrderStatusEnum"]
from enum import Enum


class OrderStatusEnum(str, Enum):
    active = "active"
    complete = "complete"
    cancelled = "cancelled"