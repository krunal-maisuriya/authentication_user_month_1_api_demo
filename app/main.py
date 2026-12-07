from fastapi import FastAPI

from app.core.config import settings
from app.core.database import Base, engine
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router


app = FastAPI(
    title=settings.APP_NAME,
    description="User Authentication Backend API",
    version="1.0.0"
)


# Router Register
app.include_router(auth_router)
app.include_router(users_router)


# Create Tables
# Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "status": "Success",
        "message": "User Authentication Backend API is working..",
        "App Name": settings.APP_NAME
    }