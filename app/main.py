from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import DBMSException
from app.core.exception_handlers import dbms_exception_handler
from app.modules.users.router import router as users_router
from app.modules.assignments.router import router as assignments_router

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)


app.add_exception_handler(
    DBMSException,
    dbms_exception_handler,
)

app.include_router(users_router)
app.include_router(assignments_router)

app.get("/")
def root():
    return {"message": "Digital Banking Management System API"}
