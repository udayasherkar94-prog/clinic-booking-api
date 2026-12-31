from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.dependencies import get_current_user, require_admin
from app.models import Slot, User
from app.schemas import SlotCreate, SlotRead

router = APIRouter(prefix="/slots", tags=["slots"])


@router.post("", response_model=SlotRead, status_code=status.HTTP_201_CREATED)
async def create_slot(
    payload: SlotCreate,
    admin: User = Depends(require_admin),
    session: AsyncSession = Depends(get_session),
):
    slot = Slot(start_time=payload.start_time, end_time=payload.end_time)
    session.add(slot)
    try:
        await session.commit()
    except IntegrityError:
        await session.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, "A slot already starts at that time")
    return slot


@router.get("", response_model=list[SlotRead])
async def list_slots(
    user: User = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
):
    now = datetime.now(timezone.utc)
    result = await session.scalars(
        select(Slot).where(Slot.start_time > now).order_by(Slot.start_time)
    )
    return result.all()