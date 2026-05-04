import uvicorn

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from src import Container, routers, DatabaseInitializer


def main():
    container: Container = Container()
    database_initializer: DatabaseInitializer = container.database_initializer()
    app: FastAPI = FastAPI()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.container = container
    database_initializer.init_database(app)
    for router in routers:
        app.include_router(router)
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == '__main__':
    main()
