from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..core.database import get_db
from ..core.dependencies import get_current_user
from ..models.activity import StepLog
from ..models.user import User
from ..schemas.activity import StepLogCreate, StepLogOut

router = APIRouter(prefix="/activity", tags=["activity"])


@router.get("/steps", response_model=List[StepLogOut])
def list_steps(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(StepLog).filter(StepLog.user_id == current_user.id).order_by(StepLog.log_date.desc()).all()


@router.post("/steps", response_model=StepLogOut)
def create_steps(log: StepLogCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    entity = StepLog(**log.model_dump())
    entity.user_id = current_user.id
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return entity
