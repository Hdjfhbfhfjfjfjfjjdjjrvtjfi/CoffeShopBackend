__all__ = ["EntityNotFoundError", "EntitySaveError", "MultipleEntityFoundError", "EntityCreationError"]
class BaseDBException(Exception):
    def __init__(self, message: str):
        self.message = message

class EntityNotFoundError(BaseDBException):
    pass

class MultipleEntityFoundError(BaseDBException):
    pass

class EntityCreationError(BaseDBException):
    pass

class EntitySaveError(BaseDBException):
    pass

