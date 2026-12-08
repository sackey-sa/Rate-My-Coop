""" Establishing Simple FastAPI connection"""
from typing import Any
from contextlib import asynccontextmanager
from fastapi import FastAPI, Response
from app.database import SessionDep, create_db_and_tables, health_check
from app.routers import companies,role, reviews




@asynccontextmanager
async def lifespan(app:FastAPI)-> Any:
    """ method Runs on every connection of the API """
    create_db_and_tables()
    yield




app = FastAPI(lifespan=lifespan)

app.include_router(companies.router)
app.include_router(role.router)
app.include_router(reviews.router)

@app.get("/ready")
def get_health(response:Response) -> None:
    """ Health of API"""
    health_check(response=response)