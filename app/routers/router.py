from fastapi import APIRouter

router = APIRouter(prefix="/api")


@router.get("/health", tags=["Health"])
async def check_health() -> dict[str, str]:
    return {"status": "ok"}
