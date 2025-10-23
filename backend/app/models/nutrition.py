from datetime import datetime, date
from sqlalchemy import String, Integer, DateTime, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from ..core.database import Base


class FoodLog(Base):
    __tablename__ = "food_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False)

    log_date: Mapped[date] = mapped_column(Date, index=True, nullable=False)
    meal_type: Mapped[str] = mapped_column(String(50), nullable=False)  # breakfast, lunch, dinner, snack
    item_name: Mapped[str] = mapped_column(String(255), nullable=False)

    calories: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    protein_g: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    carbs_g: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    fats_g: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
