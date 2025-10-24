from typing import List, Optional

from pydantic import BaseModel

# ----------- Target Schemas -------------
class TargetBase(BaseModel):
    name: str
    country: str
    notes: str | None = None
    completed: bool = False

class TargetCreate(TargetBase):
    pass

class TargetUpdate(BaseModel):
    notes: str | None = None
    completed: bool | None = None

class TargetResponse(TargetBase):
    id: int

    class Config:
        from_attributes = True

# ----------- Mission Schemas -------------

class MissionBase(BaseModel):
    completed: bool = False
    cat_id: Optional[int] = None

class MissionCreate(MissionBase):
    targets: List[TargetCreate]

class MissionResponse(MissionBase):
    id: int
    targets: List[TargetResponse]

    class Config:
        from_attributes = True

