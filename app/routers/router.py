from fastapi import APIRouter

from app.core import settings

router = APIRouter(prefix=settings.api_prefix)


@router.get("/health", tags=["Health"])
async def check_health() -> dict[str, str]:
    return {"status": "ok"}
