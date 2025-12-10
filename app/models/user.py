from sqlalchemy import Column, String, Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel

class User(BaseModel):
    __tablename__ = "users"

    first_name = Column(String)
    last_name = Column(String)
    email = Column(String, unique = True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default = True)