# AI Healthcare Appointment & Patient Assistance Platform

An AI-powered healthcare platform designed to simplify doctor appointment management and enhance patient assistance through intelligent, AI-driven capabilities.

The project combines a structured FastAPI backend with a roadmap for Agentic AI, Retrieval-Augmented Generation (RAG), and intelligent healthcare assistance.

## What is Implemented

- FastAPI application with structured backend architecture.
- REST API for retrieving doctor information.
- Appointment creation API.
- Pydantic schemas for appointment data validation.
- SQLAlchemy model for appointment management.
- Database connection configuration using environment variables.
- Service layer for appointment-related operations.
- Interactive API documentation using Swagger UI.
- Modular separation of APIs, schemas, services, database, and configuration.

## What is Planned

- PostgreSQL database integration and persistent appointment storage.
- Streamlit-based patient dashboard.
- Patient registration and authentication.
- AI-powered patient assistance using Large Language Models (LLMs).
- Agentic AI workflows using LangGraph.
- Retrieval-Augmented Generation (RAG) for healthcare knowledge retrieval.
- Vector database integration.
- Redis for caching and session management.
- Intelligent appointment assistance and patient query handling.

## Architecture

### Current Backend Architecture

```text
Patient / API Request
        ↓
FastAPI Application
        ↓
API Routes
   ├── Doctor API
   └── Appointment API
        ↓
Pydantic Schemas
        ↓
Service Layer
        ↓
SQLAlchemy Models
        ↓
Database Configuration
```

### Planned AI Architecture

```text
Patient Query
      ↓
Streamlit Dashboard
      ↓
FastAPI Backend
      ↓
AI Agent (LangGraph)
      ↓
LLM + RAG Pipeline
      ↓
Healthcare Knowledge Base
      ↓
Patient Assistance Response
```

## Technology Stack

- **Programming Language:** Python
- **Backend Framework:** FastAPI
- **API Validation:** Pydantic
- **Database ORM:** SQLAlchemy
- **Database:** PostgreSQL
- **Frontend:** Streamlit (planned)
- **AI Integration:** LLMs (planned)
- **Agentic AI:** LangChain / LangGraph (planned)
- **Retrieval:** RAG (planned)
- **Vector Database:** Planned
- **Caching:** Redis (planned)
- **API Testing:** Swagger UI / Postman
- **Version Control:** Git / GitHub

## Project Structure

```text
AI Healthcare Appointment & Patient Assistance Platform/
│
├── Backend/
│   ├── API/
│   │   ├── appointment_api.py
│   │   └── doctor_api.py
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
├── Database/
├── Frontend/
├── .gitignore
└── README.md
```

## Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd "AI Healthcare Appointment & Patient Assistance Platform"
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**macOS / Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

A `requirements.txt` file will be provided as the project dependencies are finalized.

### 4. Run the Backend

```bash
cd Backend
uvicorn main:app --reload
```

### 5. Access API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

## Development Status

<text>Currently under active development.</text>

The initial backend foundation has been established with FastAPI, doctor and appointment APIs, Pydantic schemas, SQLAlchemy models, and a modular service structure.

Database integration, frontend development, and AI-powered patient assistance are planned for upcoming development phases.

## Future Enhancements

- Complete PostgreSQL integration.
- Develop a patient-friendly web dashboard.
- Implement secure user authentication.
- Integrate LLM-powered healthcare assistance.
- Build Agentic AI workflows.
- Implement RAG-based healthcare knowledge retrieval.
- Add Redis and vector database support.
- Deploy the application to a cloud platform.

## Author

**Krishna Mahale**

Computer Engineering Graduate