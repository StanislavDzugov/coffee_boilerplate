from dependency_injector import containers, providers

from core.config import get_settings
from infrastructure.db import DatabaseClient
from infrastructure.rabbit import RabbitMQClient
from infrastructure.redis import RedisClient
from repositories.drink_repository import DrinkRepository
from services.drink_service import DrinkService


class Container(containers.DeclarativeContainer):
    """
    DI‑контейнер приложения.
    """

    config = providers.Singleton(get_settings)

    redis_client = providers.Singleton(
        RedisClient,
        config.provided.redis_url,
    )
    rabbit_client = providers.Singleton(
        RabbitMQClient,
        config.provided.rabbitmq_url,
    )

    db_client = providers.Singleton(
        DatabaseClient,
        database_url=config.provided.database_url
    )

    drink_repository = providers.Factory(
        DrinkRepository,
        session_factory=db_client.provided.session,
    )

    drink_service = providers.Factory(
        DrinkService,
        drink_repository=drink_repository,
    )
