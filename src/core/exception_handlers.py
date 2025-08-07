from fastapi import Request, status
from fastapi.responses import JSONResponse

from core.errors import DomainError, EntityNotFound  # ваши доменные исключения


async def domain_exception_handler(request: Request, exc: DomainError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": exc.__class__.__name__,
            "message": str(exc),
            "request_id": request.state.request_id,
        },
    )


async def not_found_exception_handler(
    request: Request, exc: EntityNotFound
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "error": "NotFound",
            "message": str(exc),
            "request_id": request.state.request_id,
        },
    )


async def generic_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    # на проде можно скрывать детали exc
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "InternalServerError",
            "message": "Something went wrong.",
            "request_id": request.state.request_id,
        },
    )
