
from sqlalchemy.orm import Session
from models import Student

# Create a student
def create_student(db: Session, name: str, email: str, department: str):
    student = Student(
        name=name,
        email=email,
        department=department
    )
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


# Read all students
def get_students(db: Session):
    return db.query(Student).all()


# Update a student
def update_student(db: Session, student_id: int, name: str, email: str, department: str):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student:
        student.name = name
        student.email = email
        student.department = department
        db.commit()
        db.refresh(student)

    return student


# Delete a student
def delete_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()

    if student:
        db.delete(student)
        db.commit()

    return student
