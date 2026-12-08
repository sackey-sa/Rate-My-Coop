""" SQL Database connection Code"""
import os
from collections.abc import Generator
from typing import Annotated, Any
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import sessionmaker,Session
from fastapi import Depends, Response,status
from app.models import Base

load_dotenv()
password = os.getenv("DB_PASSWORD")

engine = create_engine(f"mysql+pymysql://root:{password}@127.0.0.1:3306/ratemycoop",echo=True)

SESSION_LOCAL = sessionmaker(bind=engine)




def get_session()-> Generator[Session]:
    """ Retrieves a brandnew session for each FastAPI connnection"""
    db = SESSION_LOCAL()
    try:
        yield db
    finally:
        db.close()

SessionDep = Annotated[Session ,Depends(get_session)]

def create_db_and_tables()-> None:
    """ Function Creates all the tables from models """
    Base.metadata.create_all(engine)

def health_check(response:Response)-> Any:
    """ Database Connection health check verification"""
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status":"ok","database" : "connected"}
    except SQLAlchemyError:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return {"status" : "unavailable","database" : "disconnected"}
        