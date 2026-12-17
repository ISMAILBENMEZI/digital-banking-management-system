from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
    first_name: str = Field(min_length=2, max_length=100)
    last_name: str = Field(min_length=2, max_length=100)
    email: str = Field(max_length=255)
    role_id: int


class UserUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=2, max_length=100)
    last_name: str | None = Field(default=None, min_length=2, max_length=100)
    email: str | None = Field(default=None, min_length=2, max_length=100)


class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    status: str
    role_id: int

    model_config = ConfigDict(from_attributes=True)
