from pydantic import BaseModel, Field

# ---------- USER ----------

class UserBase(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    role: str
    phone_number: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool

    class Config:
        orm_mode = True


# ---------- TODO ----------

class TodoBase(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool

class TodoCreate(TodoBase):
    pass

class TodoResponse(TodoBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True


# ---------- AUTH ----------

class Token(BaseModel):
    access_token: str
    token_type: str


# ---------- USER ACTIONS (password etc.) ----------

class UserVerification(BaseModel):
    password: str
    new_password: str = Field(min_length=6)
