import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.accounts.router import router as accounts_router
from app.affectations.router import router as affectations_router
from app.core.config import settings
from app.core.exception_handlers import register_exception_handlers
from app.core.logging import setup_logging
from app.transactions.router import router as transactions_router
from app.users.router import router as users_router

from app.assistant.router import router as assistant_router
from app.auth.router import router as auth_router

setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Démarrage de %s", settings.APP_NAME)
    yield
    logger.info("Arrêt de l'application")


app = FastAPI(
    title=settings.APP_NAME,
    description="API de gestion bancaire pour FinBank Solutions",
    version="1.0.0",
    lifespan=lifespan,
)

register_exception_handlers(app)


app.include_router(auth_router)
app.include_router(users_router)
app.include_router(affectations_router)
app.include_router(accounts_router)
app.include_router(transactions_router)
app.include_router(assistant_router)