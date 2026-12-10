""" Service file responscible for creating,validating, and returning role specific data"""
from typing import Sequence
from app.models import Review
from app.database import SessionDep
from sqlalchemy import select




