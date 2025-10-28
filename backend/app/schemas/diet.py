from pydantic import BaseModel
from typing import Optional


class DietPlanBase(BaseModel):
    name: str
    description: Optional[str] = ""
    calories_target: Optional[int] = None
    protein_target_g: Optional[int] = None
    carbs_target_g: Optional[int] = None
    fats_target_g: Optional[int] = None


class DietPlanCreate(DietPlanBase):
    pass


class DietPlanOut(DietPlanBase):
    id: int

    class Config:
        from_attributes = True
