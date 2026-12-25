from database.connection import SessionLocal
from database.models import Appointment
from fastapi import HTTPException

def create_appointment(appointment):

    db = SessionLocal()

    try:
        new_appointment = Appointment(
            patient_name=appointment.patient_name,
            doctor_name=appointment.doctor_name,
            appointment_date=appointment.appointment_date,
            reason=appointment.reason
        )

        db.add(new_appointment)
        db.commit()
        db.refresh(new_appointment)

        return {
            "id": new_appointment.id,
            "patient_name": new_appointment.patient_name,
            "doctor_name": new_appointment.doctor_name,
            "appointment_date": new_appointment.appointment_date,
            "reason": new_appointment.reason,
            "status": new_appointment.status
        }

    finally:
        db.close()


# Get all appointments
def get_all_appointments():

    db = SessionLocal()

    try:
        appointments = db.query(Appointment).all()
        return appointments

    finally:
        db.close()

from fastapi import HTTPException


# Get appointment by ID
def get_appointment_by_id(appointment_id):

    db = SessionLocal()

    try:
        appointment = db.query(Appointment).filter(
            Appointment.id == appointment_id
        ).first()

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Appointment not found"
            )

        return appointment

    finally:
        db.close()

# UPDATE APPOINTMENT STATUS
def update_appointment_status(appointment_id, new_status):

    db = SessionLocal()

    try:
        appointment = db.query(Appointment).filter(
            Appointment.id == appointment_id
        ).first()

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Appointment not found"
            )

        appointment.status = new_status

        db.commit()
        db.refresh(appointment)

        return {
            "message": "Appointment status updated successfully",
            "id": appointment.id,
            "patient_name": appointment.patient_name,
            "status": appointment.status
        }

    finally:
        db.close()

# DELETE APPOINMENT

def delete_appointment(appointment_id):

    db = SessionLocal()

    try:
        appointment = db.query(Appointment).filter(
            Appointment.id == appointment_id
        ).first()

        if not appointment:
            raise HTTPException(
                status_code=404,
                detail="Appointment not found"
            )

        db.delete(appointment)
        db.commit()

        return {
            "message": "Appointment deleted successfully",
            "id": appointment_id
        }

    finally:
        db.close()