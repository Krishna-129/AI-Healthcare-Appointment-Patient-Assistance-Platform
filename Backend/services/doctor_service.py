from database.connection import SessionLocal
from database.models import Doctor


# CREATE DOCTOR
def create_doctor(doctor):
    db = SessionLocal()

    try:
        new_doctor = Doctor(
            doctor_name=doctor.doctor_name,
            specialization=doctor.specialization,
            qualification=doctor.qualification,
            experience=doctor.experience,
            hospital_name=doctor.hospital_name,
            city=doctor.city,
            consultation_fee=doctor.consultation_fee,
            profile_url=doctor.profile_url
        )

        db.add(new_doctor)
        db.commit()
        db.refresh(new_doctor)

        return new_doctor

    finally:
        db.close()


# GET ALL DOCTORS
def get_all_doctors():
    db = SessionLocal()

    try:
        doctors = db.query(Doctor).all()
        return doctors

    finally:
        db.close()


# GET DOCTOR BY ID
def get_doctor_by_id(doctor_id):
    db = SessionLocal()

    try:
        doctor = db.query(Doctor).filter(
            Doctor.id == doctor_id
        ).first()

        return doctor

    finally:
        db.close()


# UPDATE DOCTOR
def update_doctor(doctor_id, doctor_data):
    db = SessionLocal()

    try:
        doctor = db.query(Doctor).filter(
            Doctor.id == doctor_id
        ).first()

        if doctor is None:
            return None

        update_data = doctor_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(doctor, key, value)

        db.commit()
        db.refresh(doctor)

        return doctor

    finally:
        db.close()

# DELETE DOCTOR
def delete_doctor(doctor_id):

    db = SessionLocal()

    try:
        doctor = db.query(Doctor).filter(
            Doctor.id == doctor_id
        ).first()

        if doctor is None:
            return None

        db.delete(doctor)
        db.commit()

        return {"message": "Doctor deleted successfully"}

    finally:
        db.close()
