from sqlalchemy import Column, String, Boolean
from sqlalchemy.orm import relationship
from app.models.base import BaseModel

class HS_code(BaseModel):
    __tablename__ = "hs_codes"

    code = Column(String, nullable=False)
    name_ru = Column(String, nullable=False)
    name_en = Column(String, nullable=False)
    item = relationship("Item", back_populates="hs_code")