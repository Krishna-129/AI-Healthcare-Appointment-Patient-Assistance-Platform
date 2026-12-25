
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from database.connection import Base


# APPOINTMENT DATABASE MODEL

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    patient_name = Column(String, nullable=False)

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id"),
        nullable=True
    )

    doctor_name = Column(String, nullable=False)
    appointment_date = Column(Date, nullable=False)
    reason = Column(String, nullable=False)
    status = Column(String, default="Appointment Created")

    # Relationship with Doctor
    doctor = relationship("Doctor", back_populates="appointments")


# DOCTOR DATABASE MODEL

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    doctor_name = Column(String, nullable=False)
    specialization = Column(String, nullable=False)
    qualification = Column(String, nullable=True)
    experience = Column(Integer, nullable=True)
    hospital_name = Column(String, nullable=False)
    city = Column(String, default="Nashik")
    consultation_fee = Column(Integer, nullable=True)
    profile_url = Column(String, nullable=True)

    verification_status = Column(
        String,
        default="Pending"
    )

    # Relationship with Appointment
    appointments = relationship(
        "Appointment",
        back_populates="doctor"
    )
