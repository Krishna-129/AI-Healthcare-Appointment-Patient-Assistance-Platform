from fastapi import APIRouter
from schemas.appointment_schema import AppointmentCreate
from services.appointment_service import (
    create_appointment,
    get_all_appointments
)

router = APIRouter()


@router.get("/appointments")
def appointments():
    return get_all_appointments()


@router.post("/appointments")
def book_appointment(appointment: AppointmentCreate):
    result = create_appointment(appointment)

    return {
        "message": "Appointment created successfully",
        "appointment": result
    }