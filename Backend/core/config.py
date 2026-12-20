from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "AI Healthcare Appointment & Patient Assistance Platform"
    APP_VERSION: str = "1.0.0"
    API_PREFIX: str = "/api/v1"
    DEBUG: bool = True

settings = Settings()
