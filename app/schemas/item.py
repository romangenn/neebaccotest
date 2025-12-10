from pydantic import Field, BaseModel, ConfigDict
from typing import Optional, Annotated
from app.schemas.hs_code import HS_code_response

cirillic_symbols_validation = Annotated[str, Field(pattern=r'^[А-Яа-яЁё\s]+$')]
latin_symbols_validation = Annotated[str, Field(pattern=r'^[A-Za-z\s]+$')]

class Item_create(BaseModel):
    url:str
    description:str

class Item_update_client(BaseModel):
    url:Optional[str]
    description:Optional[str]

class Item_update_manager(Item_update_client):
    name_ru:cirillic_symbols_validation
    name_en:latin_symbols_validation
    hs_id:int

class Item_response(BaseModel):
    name_ru:str
    url:str
    description:str

    model_config = ConfigDict(
        from_attributes=True,
        extra='forbid'
    )

class ItemResponseWithHS(BaseModel):
    id: int
    name_ru: str
    name_en: str
    url: str
    description: str
    hs: Optional['HS_code_response'] = None
    
    model_config = ConfigDict(
        from_attributes=True,
        extra='forbid'
    )
