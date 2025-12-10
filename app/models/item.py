from sqlalchemy import Column, String, Boolean, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import BaseModel

class Item(BaseModel):
    __tablename__ = "items"

    name_ru = Column(String)
    name_en = Column(String)
    url = Column(String)
    description = Column(String, nullable = False)
    hs_code = Column(Integer, ForeignKey('hs_codes.id'), )
    hs = relationship("HS_code", back_populates = "items")
