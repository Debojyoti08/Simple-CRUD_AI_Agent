from langchain.tools import tool
from pydantic import BaseModel
from ..services.teacherService import *
from ..db.session import get_db

class createTeacherInput(BaseModel):
    name: str
    email: str
    address: str
    contact_no: int
    
class deleteTeacher(BaseModel):
    id: int
    name: str

@tool("create_teacher", args_schema=createTeacherInput)  
def create_teacher_tool(name: str, email: str, address: str, contact_no: int):
    """Create new teacher"""
    db = next(get_db())
    teacher = create_teacher(db, name, email, address, contact_no)
    return f"Created teacher with id {teacher.id}"

@tool("get_teacher")
def get_teacher_tool(id: int):
    """Get teacher by id"""
    db = next(get_db())
    teacher = get_teacher(db, id)
    return str(teacher)

@tool("update_teacher")
def update_teacher_tool(id: int, name: str = None, email: str = None, address: str = None, contact_no: int = None):
    """Update teacher details"""
    db = next(get_db())
    teacher = update_teacher(db, id, name, email, address, contact_no)
    return str(teacher)

@tool("delete_teacher", args_schema=deleteTeacher)
def delete_teacher_tool(id: int = None, name: str = None):
    """Delete teacher from db"""
    db = next(get_db())
    teacher = delete_teacher(db, id)
    return f"Deleted {teacher}"
    