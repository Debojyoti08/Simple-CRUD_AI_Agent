from pydantic import BaseModel

class CreateStudentSchema(BaseModel):
    name: str
    age: int
    
class UpdateStudentSchema(BaseModel):
    id: int
    name: str | None
    age: int | None
    
class GetStudentSchema(BaseModel):
    id: int
    
class DeleteStudentSchema(BaseModel):
    id: int
    