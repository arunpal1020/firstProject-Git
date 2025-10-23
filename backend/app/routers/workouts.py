from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..core.dependencies import get_current_user
from ..models.workout import WorkoutLog
from ..models.user import User
from ..schemas.workout import WorkoutLogCreate, WorkoutLogOut

router = APIRouter(prefix="/workouts", tags=["workouts"])


@router.get("/", response_model=List[WorkoutLogOut])
def list_workouts(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(WorkoutLog).filter(WorkoutLog.user_id == current_user.id).order_by(WorkoutLog.workout_date.desc()).all()


@router.post("/", response_model=WorkoutLogOut)
def create_workout(log: WorkoutLogCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    entity = WorkoutLog(**log.model_dump())
    entity.user_id = current_user.id
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity
