from pydantic import BaseModel

class CreateTeachersSchema(BaseModel):
    name: str
    email: str
    address: str
    contact_no: str
    
class GetTeacherSchema(BaseModel):
    id: int
    
class UpdateTeacherSchema(BaseModel):
    id: int
    name: str | None
    email: str | None
    address: str | None
    contact_no: str |None
    
class DeleteTeacherSchema(BaseModel):
    id: int