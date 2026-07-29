from fastapi import APIRouter

from db.sqlite import SessionDep
from models.heros import Hero
from services.heros import create_hero as create_hero_service
from services.heros import delete_hero as delete_hero_service
from services.heros import read_hero as read_hero_service
from services.heros import read_heroes as read_heroes_service

router = APIRouter(prefix="/heros", tags=["heros"])

@router.post("/")
def create_hero(hero: Hero, session: SessionDep):
    return create_hero_service(hero, session)

@router.get("/")
def read_heroes(session: SessionDep):
    return read_heroes_service(session)

@router.get("/{hero_id}")
def read_hero(hero_id: int, session: SessionDep):
    return read_hero_service(hero_id, session)

@router.delete("/{hero_id}")
def delete_hero(hero_id: int, session: SessionDep):
    return delete_hero_service(hero_id, session)