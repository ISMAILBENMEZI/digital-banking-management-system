from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import DBMSException
from app.core.exception_handlers import dbms_exception_handler


from app.modules.users.router import router as users_router
from app.modules.assignments.router import router as assignments_router
from app.modules.accounts.router import router as accounts_router
from app.modules.transactions.router import router as transactions_router
from app.modules.auth.router import router as auth_router
from app.modules.assistant.router import router as assistant_router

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
app.include_router(accounts_router)
app.include_router(transactions_router)
app.include_router(auth_router)
app.include_router(assistant_router)

app.get("/")
def root():
    return {"message": "Digital Banking Management System API"}
