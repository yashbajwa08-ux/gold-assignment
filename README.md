# Gold AI API

A simple FastAPI-based API built for the Simplify Money assignment.

## Features

- GET / → Checks if API is running
- POST /chat → Answers gold investment related queries
- POST /buy-gold → Simulates digital gold purchase

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn

## Installation

1. Clone the repository

```bash
git clone <your-repo-link>
cd gold-assignment
```

2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies

```bash
pip install fastapi uvicorn pydantic
```

4. Run the application

```bash
python3 -m uvicorn main:app --reload
```

## API Documentation

Open:

http://127.0.0.1:8000/docs

## Endpoints

### GET /

Response:

```json
{
  "message": "Gold AI API Running Successfully"
}
```

### POST /chat

Request:

```json
{
  "message": "Should I invest in gold?"
}
```

### POST /buy-gold

Request:

```json
{
  "name": "Yash",
  "amount": 10000
}
```

## Approach

- Built API using FastAPI.
- Created request models using Pydantic.
- Added a chatbot endpoint for gold-related questions.
- Added a gold purchase simulation endpoint.
- Tested endpoints using Swagger UI.

## Challenges Faced

- FastAPI setup and routing.
- JSON validation issues.
- GitHub repository setup.
- Understanding request models and API testing.

## Author

Yash Bajwa
