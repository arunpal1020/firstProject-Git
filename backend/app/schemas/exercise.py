from pydantic import BaseModel
from typing import Optional


class ExerciseBase(BaseModel):
    name: str
    category: str
    equipment: str
    target_muscles: Optional[str] = None
    instructions: Optional[str] = None
    video_url: Optional[str] = None
    recommended_sets: Optional[int] = None
    recommended_reps: Optional[int] = None


class ExerciseCreate(ExerciseBase):
    pass


class ExerciseOut(ExerciseBase):
    id: int

    class Config:
        from_attributes = True
