from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.repository.festival import FestivalRepository
from app.schema.festival import (
    FestivalCreate,
    FestivalListResponse,
    FestivalResponse,
    FestivalUpdate,
)
from app.service.festival import FestivalService

router = APIRouter(prefix="/api/festivals", tags=["festivals"])


def get_service(db: AsyncSession = Depends(get_db)) -> FestivalService:
    return FestivalService(FestivalRepository(db))


@router.post("", response_model=FestivalResponse, status_code=201)
async def create_festival(
    data: FestivalCreate,
    service: FestivalService = Depends(get_service),
):
    return await service.create(data)


@router.get("", response_model=FestivalListResponse)
async def get_festivals(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    service: FestivalService = Depends(get_service),
):
    festivals, total = await service.get_list(skip, limit)
    return FestivalListResponse(
        total=total,
        skip=skip,
        limit=limit,
        festivals=festivals,
    )


@router.get("/{festival_id}", response_model=FestivalResponse)
async def get_festival(
    festival_id: int,
    service: FestivalService = Depends(get_service),
):
    return await service.get_by_id(festival_id)


@router.put("/{festival_id}", response_model=FestivalResponse)
async def update_festival(
    festival_id: int,
    data: FestivalUpdate,
    service: FestivalService = Depends(get_service),
):
    return await service.update(festival_id, data)


@router.delete("/{festival_id}", status_code=204)
async def delete_festival(
    festival_id: int,
    service: FestivalService = Depends(get_service),
):
    await service.delete(festival_id)
