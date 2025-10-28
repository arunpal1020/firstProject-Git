from sqlalchemy.orm import Session

from ..models.exercise import Exercise


SEED_EXERCISES = [
    # Bodybuilding
    {
        "name": "Push-Up",
        "category": "bodybuilding",
        "equipment": "none",
        "target_muscles": "chest,triceps,shoulders",
        "instructions": "Start in a plank, lower chest to floor, push back up.",
        "video_url": "https://videos.example.com/pushup.mp4",
        "recommended_sets": 3,
        "recommended_reps": 12,
    },
    {
        "name": "Squat",
        "category": "bodybuilding",
        "equipment": "none",
        "target_muscles": "quads,glutes,hamstrings",
        "instructions": "Feet shoulder-width, sit back and down, stand up.",
        "video_url": "https://videos.example.com/squat.mp4",
        "recommended_sets": 4,
        "recommended_reps": 10,
    },
    # Looks-enhancing (face / posture)
    {
        "name": "Jawline Tension",
        "category": "looks",
        "equipment": "none",
        "target_muscles": "masseter,neck",
        "instructions": "Close jaw, hold gentle tension 5 seconds, relax.",
        "video_url": "https://videos.example.com/jawline.mp4",
        "recommended_sets": 3,
        "recommended_reps": 10,
    },
    {
        "name": "Neck Elongation",
        "category": "face",
        "equipment": "none",
        "target_muscles": "neck,posture",
        "instructions": "Chin tuck, elongate neck, hold 5 seconds.",
        "video_url": "https://videos.example.com/neck.mp4",
        "recommended_sets": 3,
        "recommended_reps": 12,
    },
]


def seed_exercises(db: Session) -> None:
    for data in SEED_EXERCISES:
        exists = db.query(Exercise).filter(Exercise.name == data["name"]).first()
        if not exists:
            db.add(Exercise(**data))
    db.commit()
