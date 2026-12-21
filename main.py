from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str

@app.get("/")
def home():
    return {"message": "Welcome to Student Information API"}
students = [
    {"id": 1, "name": "Arun", "age": 21, "course": "AI & DS"},
    {"id": 2, "name": "Priya", "age": 20, "course": "CSE"},
    {"id": 3, "name": "Ravi", "age": 22, "course": "ECE"}
]

@app.get("/students", response_model=list[Student])
def get_students():
    return students
@app.post("/students")
def add_student(student: Student):
    students.append(student.model_dump())
    return student
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
@app.get("/search")
def search_students(age: int):
    result = []

    for student in students:
        if student["age"] == age:
            result.append(student)

    return result
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, student in enumerate(students):
        if student["id"] == student_id:
            students[index] = updated_student.model_dump()
            return students[index]

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for index, student in enumerate(students):
        if student["id"] == student_id:
            deleted_student = students.pop(index)
            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )