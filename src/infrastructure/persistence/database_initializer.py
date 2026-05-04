__all__ = ["DatabaseInitializer"]
from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise

class DatabaseInitializer:
    def __init__(self, db_url: str) -> None:
        self.db_url = db_url

    def init_database(self, app: FastAPI) -> None:
        register_tortoise(
            app,
            db_url=f"sqlite://{self.db_url}",
            modules={'models': ["src.infrastructure.persistence.models"]},
            generate_schemas=True,
        )