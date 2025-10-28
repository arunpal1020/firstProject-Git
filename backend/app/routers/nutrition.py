from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..core.dependencies import get_current_user
from ..models.nutrition import FoodLog
from ..models.activity import WaterLog
from ..models.diet import DietPlan
from ..models.user import User
from ..schemas.nutrition import FoodLogCreate, FoodLogOut
from ..schemas.activity import WaterLogCreate, WaterLogOut
from ..schemas.diet import DietPlanCreate, DietPlanOut

router = APIRouter(prefix="/nutrition", tags=["nutrition"])


@router.get("/foods", response_model=List[FoodLogOut])
def list_foods(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(FoodLog).filter(FoodLog.user_id == current_user.id).order_by(FoodLog.log_date.desc()).all()


@router.post("/foods", response_model=FoodLogOut)
def create_food(log: FoodLogCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    entity = FoodLog(**log.model_dump())
    entity.user_id = current_user.id
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity


# Water tracking
@router.get("/water", response_model=List[WaterLogOut])
def list_water(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(WaterLog).filter(WaterLog.user_id == current_user.id).order_by(WaterLog.log_date.desc()).all()


@router.post("/water", response_model=WaterLogOut)
def create_water(log: WaterLogCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    entity = WaterLog(**log.model_dump())
    entity.user_id = current_user.id
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity


# Diet plans
@router.get("/plans", response_model=List[DietPlanOut])
def list_plans(db: Session = Depends(get_db)):
    return db.query(DietPlan).order_by(DietPlan.name.asc()).all()


@router.post("/plans", response_model=DietPlanOut)
def create_plan(plan: DietPlanCreate, db: Session = Depends(get_db)):
    entity = DietPlan(**plan.model_dump())
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity
