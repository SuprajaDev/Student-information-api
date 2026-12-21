# Student Information API

A simple REST API built using **Python and FastAPI** to manage student information.

## Features

- Get all students
- Add a new student
- Retrieve a student by ID
- Search students by age
- Update student details
- Delete a student
- Automatic data validation using Pydantic
- Interactive API documentation using Swagger UI

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python -m uvicorn main:app --reload --port 8001
```

Open Swagger UI:

http://127.0.0.1:8001/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| GET | `/students` | Get all students |
| POST | `/students` | Add a student |
| GET | `/students/{student_id}` | Get student by ID |
| GET | `/search?age=21` | Search students by age |
| PUT | `/students/{student_id}` | Update student |
| DELETE | `/students/{student_id}` | Delete student |

## Data Storage

This project currently uses an in-memory Python list. Data resets when the application restarts.

## Author

Sri Supraja M.