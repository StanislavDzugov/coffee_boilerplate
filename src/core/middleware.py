import uuid

import structlog
from fastapi import Request, Response
from starlette.middleware.base import (BaseHTTPMiddleware,
                                       RequestResponseEndpoint)


class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next: RequestResponseEndpoint
    ) -> Response:
        # Генерируем или читаем из входящих заголовков
        request_id = request.headers.get("X-Request-Id") or str(uuid.uuid4())
        # Сохраняем в state, чтобы его могли брать другие middleware/хендлеры/логика
        request.state.request_id = request_id

        # Пропускаем дальше и получаем ответ
        response = await call_next(request)
        # Добавляем в заголовки ответа
        response.headers["X-Request-Id"] = request_id
        structlog.contextvars.bind_contextvars(request_id=request_id)
        return response
