import pytest

from fastapi.testclient import TestClient

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.core.database import Base, get_db
from app.core.security import hash_password

from app.modules.users.models import User, Role, RoleName, UserStatus
from app.modules.accounts.models import Account
from app.modules.assignments.models import Assignment
from app.modules.transactions.models import (
    Transaction,
    Deposit,
    Withdrawal,
    Transfer,
)


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread":False},
        poolclass=StaticPool,
    )

    TestingSessionLocal = sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
    )

    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db 
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    db = TestingSessionLocal()

    admin_role = Role(name=RoleName.ADMIN)
    db.add(admin_role)
    db.flush()

    admin = User(
        first_name="Test",
        last_name="Admin",
        email="admin@test.com",
        password_hash=hash_password("TestPassword123!"),
        status=UserStatus.ACTIF,
        role_id=admin_role.id,
    )

    db.add(admin)
    db.commit()
    db.close()

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)
    engine.dispose()