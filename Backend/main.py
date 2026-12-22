
from fastapi import FastAPI

from API import doctor_api, appointment_api
from core.config import settings

# DATABASE IMPORTS
from database.connection import Base, engine
from database import models

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

# CREATE DATABASE TABLES
@app.on_event("startup")
def create_tables():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "AI Healthcare Platform is Running",
        "version": settings.APP_VERSION
    }


# REGISTER API ROUTERS
app.include_router(
    doctor_api.router,
    prefix=settings.API_PREFIX
)

app.include_router(
    appointment_api.router,
    prefix=settings.API_PREFIX
)
