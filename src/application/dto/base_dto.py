__all__ = ["BaseDTO"]
from pydantic import BaseModel, ConfigDict

class BaseDTO(BaseModel):
    model_config = ConfigDict(
        strict=True,
        arbitrary_types_allowed=True,
    )