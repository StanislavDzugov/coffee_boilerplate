from contextlib import AbstractContextManager
from decimal import Decimal
from typing import Callable, List, Optional

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from core.domain.drink import Drink as DrinkDomain
from models.drink import Drink as DrinkORM


class DrinkRepository:
    def __init__(
        self, session_factory: Callable[..., AbstractContextManager[AsyncSession]]
    ):
        self.session_factory = session_factory

    async def get(self, drink_id: int) -> Optional[DrinkDomain]:
        async with self.session_factory() as session:
            result = await session.execute(
                select(DrinkORM).where(DrinkORM.id == drink_id)
            )
            orm = result.scalars().first()
            if not orm:
                return
        return DrinkDomain(id=orm.id, name=orm.name, price=orm.price)

    async def list(self, skip: int = 0, limit: int = 100) -> List[DrinkDomain]:
        async with self.session_factory() as session:
            result = await session.execute(select(DrinkORM).offset(skip).limit(limit))
        return [
            DrinkDomain(id=d.id, name=d.name, price=d.price)
            for d in result.scalars().all()
        ]

    async def create(self, name: str, price: Decimal) -> DrinkDomain:
        orm = DrinkORM(name=name, price=price)
        async with self.session_factory() as session:
            session.add(orm)
            await session.commit()
            await session.refresh(orm)
        return DrinkDomain(id=orm.id, name=orm.name, price=orm.price)

    async def update(
        self, drink_id: int, name: str | None = None, price: Decimal | None = None
    ) -> DrinkDomain:
        async with self.session_factory() as session:
            result = await session.execute(
                select(DrinkORM).where(DrinkORM.id == drink_id)
            )
            orm = result.scalars().first()
            if not orm:
                return
            if name is not None:
                orm.name = name
            if price is not None:
                orm.price = price
            await session.commit()
            await session.refresh(orm)
        return DrinkDomain(id=orm.id, name=orm.name, price=orm.price)

    async def delete(self, drink_id: int) -> None:
        async with self.session_factory() as session:
            await session.execute(
                delete(DrinkORM).where(DrinkORM.id == drink_id)
            )
            await session.commit()
