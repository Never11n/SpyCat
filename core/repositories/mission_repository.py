from typing import List

from sqlalchemy.orm import Session

from core.db.models import Mission, Target, Cat
from core.repositories import CatRepository
from core.schemas.mission_schemas import MissionCreate
from core.repositories.base import AbstractRepository
from core.utils import handle_sqlalchemy_errors

class MissionRepository(AbstractRepository):
    def __init__(self, db: Session):
        self.db = db

    @handle_sqlalchemy_errors
    def get_all(self) -> List[Mission]:
        return self.db.query(Mission).all()

    @handle_sqlalchemy_errors
    def get_by_id(self, mission_id: int) -> Mission:
        return self.db.query(Mission).filter(Mission.id == mission_id).first()

    @handle_sqlalchemy_errors
    def create(self, mission_data: MissionCreate) -> Mission:
        mission = Mission(cat_id=mission_data.cat_id, completed=mission_data.completed)
        self.db.add(mission)
        self.db.flush()

        targets = [
            Target(
                name=t.name,
                country=t.country,
                notes=t.notes,
                completed=t.completed,
                mission_id=mission.id
            )
            for t in mission_data.targets
        ]
        self.db.add_all(targets)
        self.db.commit()
        self.db.refresh(mission)
        return mission

    @handle_sqlalchemy_errors
    def update(self, mission_id: int, obj_in: dict):
        mission = self.get_by_id(mission_id)
        if not mission:
            return None

        if mission.completed:
            raise ValueError("Cannot update a completed mission.")

        for key, value in obj_in.items():
            if hasattr(mission, key):
                setattr(mission, key, value)

        self.db.commit()
        self.db.refresh(mission)
        return mission

    @handle_sqlalchemy_errors
    def delete(self, mission_id: int) -> bool | None:
        mission = self.get_by_id(mission_id)
        if not mission:
            return None
        if mission.cat_id is not None:
            raise ValueError("Mission cannot be deleted because it is assigned to a cat.")
        self.db.delete(mission)
        self.db.commit()
        return True

    @handle_sqlalchemy_errors
    def assign_cat(self, mission_id: int, cat_id: int) -> Mission | None:
        mission = self.get_by_id(mission_id)

        if mission.cat_id == cat_id:
            return mission
        if not mission:
            return None

        cat_repo = CatRepository(self.db)
        cat: Cat = cat_repo.get_by_id(cat_id)
        if len(cat.missions) == 3:
            return None

        mission.cat_id = cat_id
        self.db.commit()
        self.db.refresh(mission)
        return mission
