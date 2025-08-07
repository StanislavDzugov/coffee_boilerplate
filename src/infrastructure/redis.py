import redis.asyncio as redis


class RedisClient:
    """
    Асинхронный клиент для Redis (redis-py asyncio).
    """

    def __init__(self, url: str):
        self._url = url
        self._client: redis.Redis | None = None

    async def connect(self) -> None:
        """Устанавливает асинхронное соединение с Redis."""
        self._client = redis.from_url(self._url, decode_responses=True)

    async def close(self) -> None:
        """Закрывает соединение."""
        if self._client:
            await self._client.close()

    def client(self) -> redis.Redis:
        """Возвращает активный асинхронный клиент."""
        if not self._client:
            raise RuntimeError("Redis not connected. Call connect() first.")
        return self._client
