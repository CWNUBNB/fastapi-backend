from fastapi import HTTPException

from app.model.festival import Festival
from app.repository.festival import FestivalRepository
from app.schema.festival import FestivalCreate, FestivalUpdate


class FestivalService:
    def __init__(self, repository: FestivalRepository):
        self.repository = repository

    async def create(self, data: FestivalCreate) -> Festival:
        festival = Festival(**data.model_dump())
        return await self.repository.create(festival)

    async def get_by_id(self, festival_id: int) -> Festival:
        festival = await self.repository.get_by_id(festival_id)
        if not festival:
            raise HTTPException(status_code=404, detail="Festival not found")
        return festival

    async def get_list(self, skip: int, limit: int) -> tuple[list[Festival], int]:
        return await self.repository.get_list(skip, limit)

    async def update(self, festival_id: int, data: FestivalUpdate) -> Festival:
        await self.get_by_id(festival_id)
        update_data = data.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(status_code=400, detail="No fields to update")
        festival = await self.repository.update(festival_id, update_data)
        return festival

    async def delete(self, festival_id: int) -> None:
        await self.get_by_id(festival_id)
        await self.repository.delete(festival_id)
