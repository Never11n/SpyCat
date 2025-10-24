from sqlalchemy.orm import Session

from core.db.models import Target
from core.utils import handle_sqlalchemy_errors

class TargetRepository:
    def __init__(self, db: Session):
        self.db = db

    @handle_sqlalchemy_errors
    def update(self, target_id: int, notes: str | None = None, completed: bool | None = None):
        target = self.db.query(Target).filter(Target.id == target_id).first()
        if not target:
            return None

        mission = target.mission
        if mission.completed:
            raise ValueError("Cannot update target: mission is completed.")
        if target.completed and notes is not None:
            raise ValueError("Cannot update notes for a completed target.")

        if notes is not None:
            target.notes = notes
        if completed is not None:
            target.completed = completed

        self.db.commit()
        self.db.refresh(target)
        return target
