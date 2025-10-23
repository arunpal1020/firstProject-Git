from sqlalchemy.orm import Session

from ..models.diet import DietPlan


SEED_PLANS = [
    {
        "name": "Muscle Gain Basic",
        "description": "High protein, balanced carbs and fats for hypertrophy",
        "calories_target": 2800,
        "protein_target_g": 180,
        "carbs_target_g": 300,
        "fats_target_g": 80,
    },
    {
        "name": "Fat Loss Simple",
        "description": "Calorie deficit with higher protein to preserve muscle",
        "calories_target": 1800,
        "protein_target_g": 160,
        "carbs_target_g": 150,
        "fats_target_g": 60,
    },
]


def seed_diets(db: Session) -> None:
    for data in SEED_PLANS:
        exists = db.query(DietPlan).filter(DietPlan.name == data["name"]).first()
        if not exists:
            db.add(DietPlan(**data))
    db.commit()
