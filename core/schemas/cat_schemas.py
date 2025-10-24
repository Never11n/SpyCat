from decimal import Decimal

from pydantic import BaseModel, field_validator

from services.cat_api import create_cat_api_service

class CatBase(BaseModel):
    name: str
    experience: int
    breed: str
    salary: Decimal | float

class CatResponse(CatBase):
    id: int

    class Config:
        from_attributes = True

class CatRequest(CatBase):
    @field_validator('breed', mode='after')
    @classmethod
    def validate_breed_name(cls, value):
        cat_api_service = create_cat_api_service()
        if not cat_api_service.is_breed_exists(value):
            raise ValueError(f'Breed {value} does not exist')
        return value