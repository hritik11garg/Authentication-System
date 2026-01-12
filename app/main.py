from fastapi import FastAPI
from app.api.routes.auth import router as auth_router
import app.models  # IMPORTANT: ensures models are registered
from app.db.database import engine
from app.db.base import Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router)
