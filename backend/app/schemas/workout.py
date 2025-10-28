from pydantic import BaseModel
from typing import Optional
from datetime import date


class WorkoutLogBase(BaseModel):
    user_id: int
    exercise_id: Optional[int] = None
    workout_date: date
    sets_completed: int
    reps_per_set: str
    notes: Optional[str] = None


class WorkoutLogCreate(WorkoutLogBase):
    pass


class WorkoutLogOut(WorkoutLogBase):
    id: int

    class Config:
        from_attributes = True
