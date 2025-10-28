from pydantic import BaseModel
from datetime import date


class StepLogBase(BaseModel):
    user_id: int
    log_date: date
    steps: int


class StepLogCreate(StepLogBase):
    pass


class StepLogOut(StepLogBase):
    id: int

    class Config:
        from_attributes = True


class WaterLogBase(BaseModel):
    user_id: int
    log_date: date
    milliliters: int


class WaterLogCreate(WaterLogBase):
    pass


class WaterLogOut(WaterLogBase):
    id: int

    class Config:
        from_attributes = True
