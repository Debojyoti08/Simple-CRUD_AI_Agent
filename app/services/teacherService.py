from sqlalchemy.orm import Session
from ..db.models import Teacher

def create_teacher(db: Session, name: str, email: str, address: str, contact_no: int):
    teacher = Teacher(name=name, email=email, address=address, contact_no=contact_no)
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return teacher

def get_teacher(db: Session, teacher_id: int):
    return db.query(Teacher).filter(Teacher.id == teacher_id).first()

def update_teacher(db: Session, teacher_id: int, name: None, email: None, address: None, contact_no: None):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        return None
    if name:
        teacher.name = name
    if email:
        teacher.email = email
    if address:
        teacher.address = address
    if contact_no:
        teacher.contact_no = contact_no
    db.commit()
    return teacher

def delete_teacher(db: Session, teacher_id: int, teacher_name: str):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first() or db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        return None
    db.delete(teacher)
    db.commit()
    return teacher