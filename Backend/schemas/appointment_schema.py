from pydantic import BaseModel
from datetime import date

class AppointmentCreate(BaseModel):
    patient_name: str
    doctor_id: str
    appointment_date: date
    reason: str
