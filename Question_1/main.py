from fastapi import FastAPI, HTTPException
from typing import List
from models import Student
from database import students

app = FastAPI(
    title="Student Management API",
    description="A simple REST API using FastAPI (CRUD + Filter + Search)",
    version="1.0.0"
)

@app.get("/")
def Home():
    return {"message": "Welcome to the Student Management API"}

# Create Student
@app.post("/students", response_model=Student)
def create_student(student: Student):
    students.append(student)
    return student


# Get All Students
@app.get("/students", response_model=List[Student])
def get_students():
    return students


# Get Student by ID
@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    if student_id < 0 or student_id >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")
    return students[student_id]


# Update Student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    if student_id < 0 or student_id >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")

    students[student_id] = updated_student

    return {
        "message": "Updated successfully",
        "data": updated_student
    }


# Delete Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id < 0 or student_id >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")

    deleted_student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "data": deleted_student
    }