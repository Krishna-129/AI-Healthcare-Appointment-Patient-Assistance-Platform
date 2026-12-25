from fastapi import APIRouter, HTTPException, status
from schemas.doctor_schema import DoctorCreate, DoctorUpdate
from services import doctor_service
router = APIRouter()




# CREATE DOCTOR
@router.post("/doctors")
def add_doctor(doctor: DoctorCreate):
    return doctor_service.create_doctor(doctor)


# GET ALL DOCTORS
@router.get("/doctors")
def get_doctors():
    return doctor_service.get_all_doctors()

# GET DOCTOR BY ID
@router.get("/doctors/{doctor_id}")
def get_doctor(doctor_id: int):
    doctor = doctor_service.get_doctor_by_id(doctor_id)

    if doctor is None:
        return {"message": "Doctor not found"}

    return doctor

# UPDATE DOCTOR
@router.put("/doctors/{doctor_id}")
def update_doctor(doctor_id: int, doctor: DoctorUpdate):

    updated_doctor = doctor_service.update_doctor(
        doctor_id, doctor
    )

    if updated_doctor is None:
        return {"message": "Doctor not found"}

    return updated_doctor

# DELETE DOCTOR
@router.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: int):

    result = doctor_service.delete_doctor(doctor_id)

    if result is None:
        return {"message": "Doctor not found"}

    return result