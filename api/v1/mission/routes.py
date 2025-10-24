from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.repositories import MissionRepository, TargetRepository
from core.schemas.mission_schemas import MissionCreate, MissionResponse

from core.db.connection import get_db

router = APIRouter(prefix="/api/v1/mission", tags=["missions"])

@router.get("/", response_model=list[MissionResponse])
def list_missions(db: Session = Depends(get_db)):
    repo = MissionRepository(db)
    return repo.get_all()

@router.get("/{mission_id}", response_model=MissionResponse)
def get_mission(mission_id: int, db: Session = Depends(get_db)):
    repo = MissionRepository(db)
    mission = repo.get_by_id(mission_id)
    if not mission:
        raise HTTPException(404, "Mission not found")
    return mission

@router.post("/", response_model=MissionResponse)
def create_mission(mission: MissionCreate, db: Session = Depends(get_db)):
    repo = MissionRepository(db)
    return repo.create(mission)

@router.delete("/{mission_id}")
def delete_mission(mission_id: int, db: Session = Depends(get_db)):
    repo = MissionRepository(db)
    try:
        success = repo.delete(mission_id)
        if not success:
            raise HTTPException(404, "Mission not found")
        return {"detail": "Mission deleted"}
    except ValueError as e:
        raise HTTPException(400, str(e))

@router.patch("/{mission_id}/assign/{cat_id}")
def assign_cat(mission_id: int, cat_id: int, db: Session = Depends(get_db)):
    repo = MissionRepository(db)
    mission = repo.assign_cat(mission_id, cat_id)
    if not mission:
        raise HTTPException(400, "Mission not found or cat has exceed maximum of missions")
    return mission

@router.patch("/targets/{target_id}")
def update_target(
        target_id: int,
        notes: str | None = None,
        completed: bool | None = None,
        db: Session = Depends(get_db)
):
    repo = TargetRepository(db)
    try:
        target = repo.update(target_id, notes, completed)
        if not target:
            raise HTTPException(404, "Target not found")
        return target
    except ValueError as e:
        raise HTTPException(400, str(e))
