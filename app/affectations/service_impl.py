from datetime import UTC, datetime

from app.affectations.exceptions import InvalidAssignmentException, NotMyClientException
from app.affectations.models import Affectation
from app.affectations.repository import AffectationRepository
from app.affectations.service import AffectationService
from app.core.pagination import PaginationParams
from app.users.models import RoleName, User, UserStatus
from app.users.schemas import UserUpdate
from app.users.service import UserService


class AffectationServiceImpl(AffectationService):
    def __init__(self, repo: AffectationRepository, user_service: UserService):
        self.repo = repo
        self.user_service = user_service  # on passe par le SERVICE users, jamais son repository

    def assign(self, client_id: int, manager_id: int) -> Affectation:
        client = self.user_service.get_user(client_id)
        manager = self.user_service.get_user(manager_id)
        if client.role.nom != RoleName.CLIENT:
            raise InvalidAssignmentException("L'utilisateur à affecter n'est pas un client")
        if manager.role.nom != RoleName.GESTIONNAIRE:
            raise InvalidAssignmentException("La cible n'est pas un gestionnaire")
        if manager.statut == UserStatus.BLOQUE:
            raise InvalidAssignmentException("Le gestionnaire est bloqué")

        affectation = self.repo.get_by_client(client_id)
        if affectation:
            affectation.id_gestionnaire = manager_id
            affectation.date_affectation = datetime.now(UTC)
        else:
            affectation = self.repo.add(
                Affectation(id_client=client_id, id_gestionnaire=manager_id)
            )
        self.repo.commit()
        return affectation

    def is_manager_of(self, manager_id: int, client_id: int) -> bool:
        return self.repo.exists(manager_id, client_id)

    def get_client_ids(self, manager_id: int) -> list[int]:
        return self.repo.get_client_ids(manager_id)

    def list_clients(self, manager, pagination: PaginationParams, q, sort_by, order):
        ids = self.repo.get_client_ids(manager.id)
        return self.user_service.list_users(
            pagination, q=q, ids=ids, sort_by=sort_by, order=order
        )

    def update_client(self, manager: User, client_id: int, data: UserUpdate) -> User:
        if not self.repo.exists(manager.id, client_id):
            raise NotMyClientException()
        return self.user_service.update_user(client_id, data)