from datetime import datetime

from sqlalchemy import func, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.model.festival import Festival


class FestivalRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, festival: Festival) -> Festival:
        self.db.add(festival)
        await self.db.commit()
        await self.db.refresh(festival)
        return festival

    async def get_by_id(self, festival_id: int) -> Festival | None:
        stmt = select(Festival).where(
            Festival.festival_id == festival_id,
            Festival.deleted_at.is_(None),
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_list(self, skip: int = 0, limit: int = 20) -> tuple[list[Festival], int]:
        where_clause = Festival.deleted_at.is_(None)

        count_stmt = select(func.count()).select_from(Festival).where(where_clause)
        total = (await self.db.execute(count_stmt)).scalar_one()

        stmt = (
            select(Festival)
            .where(where_clause)
            .order_by(Festival.festival_id.desc())
            .offset(skip)
            .limit(limit)
        )
        result = await self.db.execute(stmt)
        festivals = list(result.scalars().all())

        return festivals, total

    async def update(self, festival_id: int, data: dict) -> Festival | None:
        data["updated_at"] = datetime.now()
        stmt = (
            update(Festival)
            .where(Festival.festival_id == festival_id, Festival.deleted_at.is_(None))
            .values(**data)
        )
        await self.db.execute(stmt)
        await self.db.commit()
        return await self.get_by_id(festival_id)

    async def delete(self, festival_id: int) -> bool:
        stmt = (
            update(Festival)
            .where(Festival.festival_id == festival_id, Festival.deleted_at.is_(None))
            .values(deleted_at=datetime.now())
        )
        result = await self.db.execute(stmt)
        await self.db.commit()
        return result.rowcount > 0
