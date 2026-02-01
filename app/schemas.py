from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr

    class Config:
        from_attributes = True
class UserUpdate(BaseModel):
    email: EmailStr
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TaskBase(BaseModel):
    title: str
    description: str


class TaskCreate(TaskBase):
    pass


class TaskResponse(TaskBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True

class TaskUpdate(BaseModel):
    title: str
    description: str
