from datetime import date, datetime
from decimal import Decimal
from enum import Enum

from pydantic import BaseModel


# 축제 상태
class FestivalStatus(str, Enum):
    PLANNED = "PLANNED" # 계획
    ONGOING = "ONGOING" # 진행중
    ENDED = "ENDED" # 종료
    CANCELED = "CANCELED" # 취소


class FestivalCreate(BaseModel):
    title: str
    subtitle: str | None = None
    description: str | None = None
    start_date: date
    end_date: date
    status: FestivalStatus = FestivalStatus.PLANNED
    region: str | None = None
    city: str | None = None
    address: str | None = None
    detail_address: str | None = None
    latitude: Decimal | None = None
    longitude: Decimal | None = None
    organizer_name: str | None = None
    organizer_contact: str | None = None
    website_url: str | None = None
    reservation_url: str | None = None
    main_image_url: str | None = None
    poster_image_url: str | None = None
    is_free: bool = True


class FestivalUpdate(BaseModel):
    title: str | None = None
    subtitle: str | None = None
    description: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: FestivalStatus | None = None
    region: str | None = None
    city: str | None = None
    address: str | None = None
    detail_address: str | None = None
    latitude: Decimal | None = None
    longitude: Decimal | None = None
    organizer_name: str | None = None
    organizer_contact: str | None = None
    website_url: str | None = None
    reservation_url: str | None = None
    main_image_url: str | None = None
    poster_image_url: str | None = None
    is_free: bool | None = None


class FestivalResponse(BaseModel):
    festival_id: int
    title: str
    subtitle: str | None
    description: str | None
    start_date: date
    end_date: date
    status: FestivalStatus
    region: str | None
    city: str | None
    address: str | None
    detail_address: str | None
    latitude: Decimal | None
    longitude: Decimal | None
    organizer_name: str | None
    organizer_contact: str | None
    website_url: str | None
    reservation_url: str | None
    main_image_url: str | None
    poster_image_url: str | None
    view_count: int
    like_count: int
    is_free: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class FestivalListResponse(BaseModel):
    total: int
    skip: int
    limit: int
    festivals: list[FestivalResponse]
