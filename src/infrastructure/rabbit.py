from aio_pika import RobustChannel, RobustConnection, connect_robust


class RabbitMQClient:
    """
    Асинхронный клиент для RabbitMQ (aio-pika).
    """

    def __init__(self, url: str):
        self._url = url
        self.connection: RobustConnection | None = None
        self.channel: RobustChannel | None = None

    async def connect(self) -> None:
        """Устанавливает соединение и создаёт канал."""
        self.connection = await connect_robust(self._url)
        self.channel = await self.connection.channel()

    async def close(self) -> None:
        """Закрывает канал и соединение."""
        if self.channel:
            await self.channel.close()
        if self.connection:
            await self.connection.close()

    async def publish(
        self, exchange_name: str, routing_key: str, message: bytes
    ) -> None:
        """Публикация сообщения в указанном exchange."""
        if not self.channel:
            raise RuntimeError("RabbitMQ channel is not initialized.")
        exchange = await self.channel.declare_exchange(exchange_name)
        await exchange.publish(
            message,
            routing_key=routing_key,
        )
