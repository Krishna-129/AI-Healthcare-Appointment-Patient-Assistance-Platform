from fastapi import APIRouter, status
from schemas.appointment_schema import AppointmentCreate
from services.appointment_service import (
    create_appointment,
    get_all_appointments,
    get_appointment_by_id,
    update_appointment_status,
    delete_appointment
)

router = APIRouter()


# GET ALL APPOINTMENTS
@router.get("/appointments")
def appointments():
    return get_all_appointments()


# GET APPOINTMENT BY ID
@router.get("/appointments/{appointment_id}")
def appointment_by_id(appointment_id: int):
    return get_appointment_by_id(appointment_id)

# UPDATE APPOINTMENT STATUS
@router.put("/appointments/{appointment_id}/status")
def update_status(appointment_id: int, new_status: str):

    return update_appointment_status(appointment_id, new_status)


# CREATE NEW APPOINTMENT
@router.post(
    "/appointments",
    status_code=status.HTTP_201_CREATED
)
def book_appointment(appointment: AppointmentCreate):

    result = create_appointment(appointment)

    return {
        "message": "Appointment created successfully",
        "appointment": result
    }

# DELETE APPOINTMENT
@router.delete("/appointments/{appointment_id}")
def remove_appointment(appointment_id: int):

    return delete_appointment(appointment_id)