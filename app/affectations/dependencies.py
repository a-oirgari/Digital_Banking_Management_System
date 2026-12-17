from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.affectations.repository import AffectationRepository
from app.affectations.service import AffectationService
from app.affectations.service_impl import AffectationServiceImpl
from app.core.database import get_db
from app.users.dependencies import UserServiceDep

def get_affectation_repository(db: Annotated[Session, Depends(get_db)]) -> AffectationRepository:
    return AffectationRepository(db)

def get_affectation_service(
        repo: Annotated[AffectationRepository, Depends(get_affectation_repository)],
        user_service: UserServiceDep,
) -> AffectationService:
    return AffectationServiceImpl(repo, user_service)

AffectationServiceDep = Annotated[AffectationService, Depends(get_affectation_service)]