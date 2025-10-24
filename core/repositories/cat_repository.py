from sqlalchemy.orm import Session

from core.schemas.cat_schemas import CatRequest
from core.db.models import Cat
from core.repositories.base import AbstractRepository
from core.utils import handle_sqlalchemy_errors


class CatRepository(AbstractRepository):
    def __init__(self, db: Session):
        self.db = db

    @handle_sqlalchemy_errors
    def get_all(self) -> list[Cat]:
        return self.db.query(Cat).all()

    @handle_sqlalchemy_errors
    def get_by_id(self, cat_id: int) -> Cat:
        return self.db.query(Cat).filter(Cat.id == cat_id).first()

    @handle_sqlalchemy_errors
    def create(self, cat_data: CatRequest) -> Cat:
        new_cat = Cat(**cat_data.model_dump())
        self.db.add(new_cat)
        self.db.commit()
        self.db.refresh(new_cat)
        return new_cat

    @handle_sqlalchemy_errors
    def update(self, cat_id: int, cat_data: dict) -> Cat | None:
        cat = self.get_by_id(cat_id)
        if not cat:
            return None
        for key, value in cat_data.items():
            setattr(cat, key, value)
        self.db.commit()
        self.db.refresh(cat)
        return cat

    @handle_sqlalchemy_errors
    def delete(self, cat_id: int) -> bool | None:
        cat = self.get_by_id(cat_id)
        if not cat:
            return None
        self.db.delete(cat)
        self.db.commit()
        return True
