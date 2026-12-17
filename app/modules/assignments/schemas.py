from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AssignmentCreate(BaseModel):
    client_id: int
    manager_id: int


class AssignmentUpdate(BaseModel):
    manager_id: int


class AssignmentResponse(BaseModel):
    id: int
    client_id: int
    manager_id: int
    assigned_at: datetime

    model_config = ConfigDict(from_attributes=True)
