from datetime import datetime, date
from sqlalchemy import String, Integer, DateTime, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from ..core.database import Base


class WorkoutLog(Base):
    __tablename__ = "workout_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False)
    exercise_id: Mapped[int] = mapped_column(Integer, ForeignKey("exercises.id", ondelete="SET NULL"), index=True, nullable=True)

    workout_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)

    # JSON-like strings to keep 2.0 SQLAlchemy simple without dialects
    sets_completed: Mapped[int] = mapped_column(Integer, nullable=False, default=3)
    reps_per_set: Mapped[str] = mapped_column(String(255), nullable=False, default="12,12,12")

    notes: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
