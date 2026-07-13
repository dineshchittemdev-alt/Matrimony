from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import schemas, crud
from app.db.session import get_db

router = APIRouter(prefix="/profiles", tags=["profiles"])


@router.post("/", response_model=schemas.ProfileOut)
def create_profile(profile: schemas.ProfileCreate, user_id: int, db: Session = Depends(get_db)):
    return crud.create_profile(db, user_id, profile)
