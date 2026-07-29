from fastapi import FastAPI

from api.route import v1_router
from db.sqlite import create_db_and_tables

app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


app.include_router(v1_router)