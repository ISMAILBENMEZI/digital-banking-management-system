from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.assignments.models import Assignment

class AssignmentRepository:
    def __init__(self , db: Session):
        self.db = db

    def get_by_id(self , assignment_id:int) -> Assignment | None:
        return self.db.get(Assignment , assignment_id)

    def get_by_client_id(self , client_id:int) -> Assignment | None:
        statement = select(Assignment).where(Assignment.client_id == client_id)
        return self.db.scalar(statement)

    def get_by_manager_id(self , manager_id:int)->list[Assignment]:
        statement = select(Assignment).where(Assignment.manager_id == manager_id)
        return list(self.db.scalars(statement).all())

    def create(self , assignment: Assignment) -> Assignment:
        self.db.add(assignment)
        self.db.flush()
        self.db.refresh(assignment)
        return assignment

    

    