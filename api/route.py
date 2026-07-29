

from fastapi import APIRouter

from api.heros.route import router as heros_router

v1_router = APIRouter(prefix="/api", tags=["api"])


v1_router.include_router(heros_router)