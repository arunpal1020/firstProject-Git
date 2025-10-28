from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List, Optional

from ..core.database import get_db
from ..models.exercise import Exercise
from ..schemas.exercise import ExerciseOut

router = APIRouter(prefix="/exercises", tags=["exercises"])


@router.get("/", response_model=List[ExerciseOut])
def list_exercises(db: Session = Depends(get_db), category: Optional[str] = None):
    q = db.query(Exercise)
    if category:
        q = q.filter(Exercise.category == category)
    return q.order_by(Exercise.name.asc()).all()


@router.get("/{exercise_id}", response_model=ExerciseOut)
def get_exercise(exercise_id: int, db: Session = Depends(get_db)):
    exercise = db.get(Exercise, exercise_id)
    return exercise
