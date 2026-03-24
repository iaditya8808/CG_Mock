from fastapi import FastAPI, HTTPException
from typing import List
from pydantic import BaseModel

app = FastAPI(
    title="Student Management API",
    description="Simple FastAPI CRUD API for students",
    version="1.0"
)

# Student Model

class Student(BaseModel):
    name: str
    age: int
    course: str


# Temporary Database (list)
students = []

# Home Endpoint


@app.get("/")
def home():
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


# Delete Student


@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id < 0 or student_id >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")

    student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "data": student
    }