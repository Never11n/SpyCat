from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from core.schemas.cat_schemas import CatRequest, CatResponse
from core.db.connection import get_db
from core.repositories import CatRepository

router = APIRouter(prefix="/api/v1/cat", tags=["Cats"])

@router.get("/", response_model=list[CatResponse])
def list_cats(db: Session = Depends(get_db)):
    repo = CatRepository(db)
    try:
        return repo.get_all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


@router.get("/{cat_id}", response_model=CatResponse)
def get_cat(cat_id: int, db: Session = Depends(get_db)):
    repo = CatRepository(db)
    try:
        cat = repo.get_by_id(cat_id)
        if not cat:
            raise HTTPException(404, "Cat not found")
        return cat
    except SQLAlchemyError as e:
        raise HTTPException(500, f"Database error: {str(e)}")


@router.post("/", response_model=CatResponse)
def create_cat(cat: CatRequest, db: Session = Depends(get_db)):
    repo = CatRepository(db)
    try:
        return repo.create(cat)
    except SQLAlchemyError as e:
        raise HTTPException(500, f"Failed to create cat: {str(e)}")


@router.patch("/{cat_id}", response_model=CatResponse)
def update_cat(cat_id: int, salary: float, db: Session = Depends(get_db)):
    repo = CatRepository(db)
    try:
        updated = repo.update(cat_id, {"salary": salary})
        if not updated:
            raise HTTPException(404, "Cat not found")
        return updated
    except SQLAlchemyError as e:
        raise HTTPException(500, f"Failed to update cat: {str(e)}")


@router.delete("/{cat_id}")
def delete_cat(cat_id: int, db: Session = Depends(get_db)):
    repo = CatRepository(db)
    try:
        deleted = repo.delete(cat_id)
        if not deleted:
            raise HTTPException(404, "Cat not found")
        return {"detail": "Cat deleted"}
    except SQLAlchemyError as e:
        raise HTTPException(500, f"Failed to delete cat: {str(e)}")