import logging

from fastapi import FastAPI

from container import Container
from core.errors import DomainError, EntityNotFound
from core.exception_handlers import (domain_exception_handler,
                                     generic_exception_handler,
                                     not_found_exception_handler)
from core.logging import configure_logging
from core.middleware import RequestIDMiddleware

configure_logging()


def create_app() -> FastAPI:
    """
    Создаёт и настраивает экземпляр FastAPI с DI-контейнером.
    """
    # Инициализируем контейнер и получаем настройки
    container = Container()
    settings = container.config()
    app = FastAPI(
        title=settings.app_name,
        version=settings.version,
        debug=settings.debug,
        root_path=settings.api_prefix,
    )
    logging.error(app.docs_url)
    app.container = container
    container.wire(modules=["api.dependencies", "api.drink.router"])

    # Middleware и обработчики ошибок
    app.add_middleware(RequestIDMiddleware)
    app.add_exception_handler(DomainError, domain_exception_handler)
    app.add_exception_handler(EntityNotFound, not_found_exception_handler)
    app.add_exception_handler(Exception, generic_exception_handler)

    @app.on_event("startup")
    async def on_startup():
        # только Redis и Rabbit — база подключается сама
        container.init_resources()
        await container.redis_client().connect()
        await container.rabbit_client().connect()

    @app.on_event("shutdown")
    async def on_shutdown():
        # закрываем Redis/Rabbit
        await container.redis_client().close()
        await container.rabbit_client().close()
        container.shutdown_resources()

    # Подключаем роутеры
    from api.drink.router import router as api_drink_router

    app.include_router(api_drink_router, prefix=settings.api_prefix)

    return app
