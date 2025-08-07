from typing import List

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, status

from api.dependencies import get_current_user
from api.drink.schemas import DrinkCreateSchema, DrinkReadSchema, DrinkUpdateSchema
from container import Container
from dtos.user import UserDTO
from services.drink_service import DrinkService

router = APIRouter(prefix="/drinks", tags=["drinks"])


@router.get("/", response_model=List[DrinkReadSchema])
@inject
async def list_drinks(
    skip: int = 0,
    limit: int = 100,
    user: UserDTO = Depends(get_current_user),
    service: DrinkService = Depends(Provide[Container.drink_service]),
):
    return await service.list_drinks(skip, limit)


@router.post(
    "/",
    response_model=DrinkReadSchema,
    status_code=status.HTTP_201_CREATED,
)
@inject
async def create_drink(
    payload: DrinkCreateSchema,
    user: UserDTO = Depends(get_current_user),
    service: DrinkService = Depends(Provide[Container.drink_service]),
):
    # все ошибки DomainError -> обработает глобальный handler
    return await service.create_drink(payload.name, payload.price)


@router.get("/{drink_id}", response_model=DrinkReadSchema)
@inject
async def get_drink(
    drink_id: int,
    user: UserDTO = Depends(get_current_user),
    service: DrinkService = Depends(Provide[Container.drink_service]),
):
    return await service.get_drink(drink_id)


@router.patch("/{drink_id}", response_model=DrinkReadSchema)
@inject
async def update_drink(
    drink_id: int,
    payload: DrinkUpdateSchema,
    user: UserDTO = Depends(get_current_user),
    service: DrinkService = Depends(Provide[Container.drink_service]),
):
    update_data = payload.dict(exclude_unset=True)
    return await service.update_drink(drink_id, **update_data)


@router.delete("/{drink_id}", status_code=status.HTTP_204_NO_CONTENT)
@inject
async def delete_drink(
    drink_id: int,
    user: UserDTO = Depends(get_current_user),
    service: DrinkService = Depends(Provide[Container.drink_service]),
):
    await service.delete_drink(drink_id)
