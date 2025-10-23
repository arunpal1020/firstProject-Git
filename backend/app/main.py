import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.config import get_settings
from .core.database import Base, engine
from .routers import auth as auth_router
from .routers import users as users_router
from .routers import exercises as exercises_router
from .routers import workouts as workouts_router
from .routers import nutrition as nutrition_router
from .routers import activity as activity_router
from .seeds.exercises import seed_exercises
from .seeds.diets import seed_diets

settings = get_settings()

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    # Create tables
    Base.metadata.create_all(bind=engine)

    # Seed initial data
    from .core.database import SessionLocal

    with SessionLocal() as db:
        seed_exercises(db)
        seed_diets(db)


# Routers
app.include_router(auth_router.router)
app.include_router(users_router.router)
app.include_router(exercises_router.router)
app.include_router(workouts_router.router)
app.include_router(nutrition_router.router)
app.include_router(activity_router.router)


@app.get("/")
def read_root():
    return {"status": "ok", "app": settings.app_name}


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
