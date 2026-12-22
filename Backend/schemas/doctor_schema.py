from pydantic import BaseModel, Field
from typing import Optional


# CREATE DOCTOR
class DoctorCreate(BaseModel):

    doctor_name: str = Field(..., min_length=3)
    specialization: str
    qualification: Optional[str] = None
    experience: Optional[int] = None
    hospital_name: str
    city: str = "Nashik"
    consultation_fee: Optional[int] = None
    profile_url: Optional[str] = None


# UPDATE DOCTOR
class DoctorUpdate(BaseModel):

    doctor_name: Optional[str] = None
    specialization: Optional[str] = None
    qualification: Optional[str] = None
    experience: Optional[int] = None
    hospital_name: Optional[str] = None
    city: Optional[str] = None
    consultation_fee: Optional[int] = None
    profile_url: Optional[str] = None