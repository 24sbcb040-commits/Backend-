
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models
import crud
from database import engine, SessionLocal

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create student
@app.post("/students")
def create_student(
    name: str,
    email: str,
    department: str,
    db: Session = Depends(get_db)
):
    return crud.create_student(db, name, email, department)


# Read all students
@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


# Update student
@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    name: str,
    email: str,
    department: str,
    db: Session = Depends(get_db)
):
    return crud.update_student(
        db, student_id, name, email, department
    )


# Delete student
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_student(db, student_id)
