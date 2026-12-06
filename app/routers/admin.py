from fastapi import APIRouter, Depends

from app.dependencies import require_admin
from app.models import User

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/ping")
async def admin_ping(admin: User = Depends(require_admin)):
    return {"status": "admin ok"}