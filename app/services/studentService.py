from sqlalchemy.orm import Session
from ..db.models import Student

def create_student(db: Session, name: str, age: int):
    student = Student(name = name, age = age)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

def get_student(db: Session, student_id: int):
    return db.query(Student).filter(Student.id == student_id).first()

def update_student(db: Session, student_id: int, name = None, age = None):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        return None
    if name:
        student.name = name
    if age:
        student.age = age
    db.commit()
    return student

def delete_student(db: Session, student_id: int, student_name: str):
    student = db.query(Student).filter(Student.id == student_id).first() or db.query(Student).filter(Student.name == student_name).first()
    if not student:
        return None
    db.delete(student)
    db.commit()
    return student