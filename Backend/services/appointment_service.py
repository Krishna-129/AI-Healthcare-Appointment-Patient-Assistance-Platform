from database.connection import SessionLocal
from database.models import Appointment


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