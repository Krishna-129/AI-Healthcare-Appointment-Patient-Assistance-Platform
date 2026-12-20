from fastapi import FastAPI

from API import doctor_api, appointment_api
from core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

@app.get("/")
def home():
    return {
        "message": "AI Healthcare Platform is Running",
        "version": settings.APP_VERSION
    }

app.include_router(
    doctor_api.router,
    prefix=settings.API_PREFIX
)

app.include_router(
    appointment_api.router,
    prefix=settings.API_PREFIX
)
