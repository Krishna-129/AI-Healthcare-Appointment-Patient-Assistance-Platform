# AI Healthcare Appointment & Patient Assistance Platform

An AI-powered healthcare platform designed to simplify appointment management and provide intelligent patient assistance through Deep Learning, Generative AI, and Agentic AI technologies.

The platform aims to connect patients with healthcare services through an integrated application featuring appointment booking, symptom classification, medical image analysis, and AI-powered healthcare assistance.

---

## Overview

The AI Healthcare Appointment & Patient Assistance Platform aims to provide a centralized system for patient appointment management and intelligent healthcare assistance.

The project combines backend development, database management, Deep Learning, and Generative AI to develop an extensible healthcare application.

The system is being developed using Python and FastAPI, with plans to integrate Streamlit for the frontend and TensorFlow/Keras for Deep Learning capabilities.

## Key Features

### Implemented Features

- FastAPI backend application.
- REST API development.
- Doctor listing API.
- Appointment creation API.
- Appointment request validation.
- Interactive API documentation using Swagger UI.
- Modular backend project structure.
- Git and GitHub version control.

### Planned Features

**1. Patient Management**
- Patient registration and login.
- Patient profile management.
- Appointment history.
- Patient dashboard.

**2. Appointment Management**
- Doctor availability management.
- Appointment scheduling.
- Appointment status tracking.
- Appointment history management.

**3. Deep Learning Integration**

The platform will include two independent Deep Learning modules.

**ANN – Symptom Classification**
- Process structured patient-entered symptoms.
- Classify broad symptom categories using an Artificial Neural Network.
- Train and evaluate models using TensorFlow and Keras.

**CNN – Medical Image Classification**
- Process supported medical images, initially chest X-rays.
- Perform image classification using a Convolutional Neural Network.
- Train and evaluate models using TensorFlow and Keras.

Both models will be independently trained, evaluated, and integrated with the FastAPI backend through dedicated prediction endpoints.

**Note:** These modules are intended for educational and research purposes. Their outputs will not be treated as medical diagnoses or substitutes for professional medical evaluation.

**4. AI Healthcare Assistant**
- LLM-powered conversational assistance.
- Healthcare information retrieval using RAG.
- Integration with a Vector Database.
- Agentic AI workflows using LangChain and LangGraph.
- Context-aware patient assistance using trusted information sources.

**5. Frontend Dashboard**
- Patient dashboard using Streamlit.
- Appointment booking interface.
- Symptom checker interface.
- Medical image upload interface.
- AI healthcare assistant interface.

**6. Backend and Database**
- PostgreSQL database integration.
- SQLAlchemy ORM.
- Redis caching.
- REST API integration.
- Model-serving endpoints.

---

## System Architecture

The planned application architecture follows a modular design.

```text
                 PATIENT
                    |
                    v
          STREAMLIT FRONTEND
                    |
                    v
             FASTAPI BACKEND
                    |
          +---------+----------+
          |         |          |
          v         v          v
      APPOINTMENT  DEEP       AI ASSISTANT
      MANAGEMENT  LEARNING    MODULE
                    |          |
               +----+----+   +--+------+
               |         |   |         |
              ANN       CNN  LLM       RAG
               |         |   |         |
               v         v   v         v
           Symptom    Medical LangGraph Vector
           Category   Images  Workflows Database
                    |
                    v
             POSTGRESQL
                    |
                    v
                  REDIS
```

## Technology Stack

### Programming Language
- Python

### Backend Development
- FastAPI
- Uvicorn
- REST APIs
- Pydantic

### Database
- PostgreSQL
- SQL
- SQLAlchemy
- Redis

### Deep Learning
- TensorFlow
- Keras
- Artificial Neural Networks (ANN)
- Convolutional Neural Networks (CNN)

### Generative AI and Agentic AI
- Large Language Models (LLMs)
- LangChain
- LangGraph
- Retrieval-Augmented Generation (RAG)
- Vector Database

### Frontend
- Streamlit
- HTML
- CSS

### Development and Testing Tools
- Visual Studio Code
- Jupyter Notebook
- Postman
- Swagger UI
- Git
- GitHub

---

## Project Structure

Current and planned project structure:

```text
AI Healthcare Appointment & Patient Assistance Platform/
│
├── Backend/
│   ├── API/
│   │   ├── doctor_api.py
│   │   └── appointment_api.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── models.py
│   │
│   ├── schemas/
│   │   └── appointment_schema.py
│   │
│   ├── services/
│   │   └── appointment_service.py
│   │
│   └── main.py
│
├── DeepLearning/                 # Planned
│   ├── ANN/
│   │   ├── Dataset/
│   │   ├── Notebooks/
│   │   ├── Models/
│   │   └── preprocessing.py
│   │
│   └── CNN/
│       ├── Dataset/
│       ├── Notebooks/
│       ├── Models/
│       └── preprocessing.py
│
├── Database/
│
├── Frontend/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- PostgreSQL (for planned database integration).
- Git.
- Visual Studio Code (recommended).

### 1. Clone the Repository

```bash
git clone https://github.com/Krishna-129/AI-Healthcare-Appointment-Patient-Assistance-Platform.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Healthcare-Appointment-Patient-Assistance-Platform
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the FastAPI Backend

Navigate to the Backend directory:

```bash
cd Backend
```

Start the application:

```bash
uvicorn main:app --reload
```

### 6. Access API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

Swagger UI provides interactive documentation for exploring and testing the available APIs.

---

## API Endpoints

Current backend endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application status |
| GET | `/api/v1/doctors` | Retrieve doctor information |
| POST | `/api/v1/appointments` | Create an appointment |

Planned Deep Learning endpoints:

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/predictions/symptoms` | ANN symptom classification |
| POST | `/api/v1/predictions/chest-xray` | CNN medical image classification |

The Deep Learning endpoints will be added after model development and integration.

---

## Development Roadmap

The project is being developed in the following phases:

**Phase 1 – Backend Development**
- FastAPI application setup.
- REST API development.
- Doctor and appointment APIs.
- Database integration.

**Phase 2 – Deep Learning Development**
- Symptom dataset preparation.
- ANN model development and evaluation.
- Medical image dataset preparation.
- CNN model development and evaluation.
- Integration of trained models with FastAPI.

**Phase 3 – Frontend Development**
- Streamlit application setup.
- Patient dashboard.
- Appointment booking interface.
- Symptom classification interface.
- Medical image upload interface.

**Phase 4 – Generative AI and Agentic AI**
- LLM integration.
- RAG pipeline development.
- Vector Database integration.
- LangChain and LangGraph workflows.
- AI healthcare assistant.

**Phase 5 – Testing and Deployment**
- API testing using Postman.
- Model testing and evaluation.
- Frontend and backend integration testing.
- GitHub project documentation.
- Cloud deployment.

---

## Future Enhancements

- RNN/LSTM-based analysis of sequential patient health measurements.
- Advanced healthcare data analysis.
- Enhanced AI-powered patient assistance.
- Improved model evaluation and performance.
- Additional healthcare information retrieval capabilities.
- Cloud deployment and scalability.

---

## Project Status

The project is currently under active development.

The initial FastAPI backend and basic doctor and appointment APIs have been implemented and tested through Swagger UI.

Database integration, Deep Learning models, frontend development, and Generative AI capabilities are planned for subsequent development phases.

---

## Author

**Krishna Mahale**

Computer Engineering Graduate

GitHub: https://github.com/Krishna-129

---

*This project is developed for educational and research purposes. It is not intended to replace professional medical advice, diagnosis, or treatment.*