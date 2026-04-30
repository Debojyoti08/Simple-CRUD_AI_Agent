from langchain.tools import tool
from pydantic import BaseModel
from ..services.studentService import *
from ..db.session import get_db

# ---------- SCHEMAS ----------

class CreateStudentInput(BaseModel):
    name: str
    age: int

class DeleteStudentInput(BaseModel):
    id: int = None
    name: str = None

# ---------- TOOLS ----------

@tool("create_student", args_schema=CreateStudentInput)
def create_student_tool(name: str, age: int):
    """Create a new student"""
    db = next(get_db())
    student = create_student(db, name, age)
    return f"Created student with id {student.id}"


@tool("get_student")
def get_student_tool(id: int):
    """Get student by ID"""
    db = next(get_db())
    student = get_student(db, id)
    return str(student)


@tool("update_student")
def update_student_tool(id: int, name: str = None, age: int = None):
    """Update student details"""
    db = next(get_db())
    student = update_student(db, id, name, age)
    return str(student)


@tool("delete_student", args_schema=DeleteStudentInput)
def delete_student_tool(id: int = None, name: str = None):
    """Delete student by ID or name"""
    db = next(get_db())
    student = delete_student(db, id, name)
    return f"Deleted {student}"
