__all__ = ["validation_error_to_error_list", "request_json_to_pydantic_json_format"]
from pydantic_core import ValidationError

def validation_error_to_error_list(validation_error: ValidationError) -> list[str]:
    return [err["msg"].split(",", 1)[1][1:] for err in validation_error.errors()]

def request_json_to_pydantic_json_format(json: dict) -> str:
    return str(json).replace("'", '"')