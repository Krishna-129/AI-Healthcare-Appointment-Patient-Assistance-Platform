from fastapi import APIRouter

router = APIRouter()

@router.get("/doctors")
def doctors():
    return {
        "doctors": [
            "Cardiologist",
            "Dentist",
            "General Physician"
        ]
    }
