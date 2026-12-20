from pydantic import BaseModel
from datetime import date

class AppointmentCreate(BaseModel):
    patient_name: str
    doctor_name: str
    appointment_date: date
    reason: str
