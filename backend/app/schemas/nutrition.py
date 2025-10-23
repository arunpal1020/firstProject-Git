from pydantic import BaseModel
from typing import Optional
from datetime import date


class FoodLogBase(BaseModel):
    user_id: int
    log_date: date
    meal_type: str
    item_name: str
    calories: int
    protein_g: int
    carbs_g: int
    fats_g: int


class FoodLogCreate(FoodLogBase):
    pass


class FoodLogOut(FoodLogBase):
    id: int

    class Config:
        from_attributes = True
