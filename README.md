# FastAPI Series

A beginner-friendly repository documenting my journey of learning **FastAPI** through basic concepts, practical examples, and hands-on exercises.

## Topics Covered

- FastAPI introduction and setup
- Creating API endpoints
- HTTP methods (GET, POST, PUT, DELETE)
- Path parameters
- Query parameters
- Request handling
- Data validation using Pydantic
- Creating DTOs (Data Transfer Objects)
- CRUD operations

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic

## Installation

Clone the repository:

```bash
git clone https://github.com/SAWAL52/fast-api-series.git
cd fast-api-series
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --reload
```

## API Documentation

Once the server is running, visit:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Learning Goal

To understand the fundamentals of FastAPI and gradually develop the skills required to build RESTful APIs using Python.

---

*Learning by building, one API at a time.*