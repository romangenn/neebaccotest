from pydantic import Field, BaseModel, ConfigDict
from typing import Optional, Annotated

ten_digits_validation = Annotated[str, Field(pattern=r'^\d{10}$')]
cirillic_symbols_validation = Annotated[str, Field(pattern=r'^[А-Яа-яЁё\s]+$')]
latin_symbols_validation = Annotated[str, Field(pattern=r'^[A-Za-z\s]+$')]

class HS_code_create(BaseModel):
    code: ten_digits_validation
    name_ru: cirillic_symbols_validation
    name_en: latin_symbols_validation

class HS_code_update(BaseModel):
    code: Optional[ten_digits_validation]
    name_ru: Optional[cirillic_symbols_validation]
    name_en: Optional[latin_symbols_validation]

class HS_code_response(BaseModel):
    id:int
    code:str
    name_ru:str
    name_en:str

    model_config = ConfigDict(
        from_attributes=True,
        extra='forbid'
    )