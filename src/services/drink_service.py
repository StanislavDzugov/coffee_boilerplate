from decimal import Decimal
from typing import List

from core.domain.drink import Drink as DrinkDomain
from repositories.drink_repository import DrinkRepository
from core.errors import EntityNotFound


class DrinkService:
    def __init__(self, drink_repository: DrinkRepository):
        self.repo = drink_repository

    async def get_drink(self, drink_id: int) -> DrinkDomain:
        drink = await self.repo.get(drink_id)
        if drink is None:
            raise EntityNotFound("Drink", drink_id)
        return drink

    async def list_drinks(self, skip: int = 0, limit: int = 100) -> List[DrinkDomain]:
        return await self.repo.list(skip, limit)

    async def create_drink(self, name: str, price: Decimal) -> DrinkDomain:
        return await self.repo.create(DrinkDomain(name, price))

    async def update_drink(
        self, drink_id: int, name: str | None = None, price: Decimal | None = None
    ) -> DrinkDomain:
        drink =  await self.repo.update(drink_id, name, price)
        if drink is None:
            raise EntityNotFound("Drink", drink_id)
        return drink

    async def delete_drink(self, drink_id: int) -> None:
        await self.repo.delete(drink_id)
