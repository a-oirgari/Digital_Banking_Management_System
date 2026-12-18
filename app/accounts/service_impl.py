import secrets
from decimal import Decimal

from app.accounts.exceptions import (
    AccountAccessDeniedException,
    AccountAlreadyExistsException,
    AccountBlockedException,
    AccountNotFoundException,
    InsufficientFundsException,
    NotAClientException,
)
from app.accounts.models import AccountStatus, AccountType, Compte
from app.accounts.repository import AccountRepository
from app.accounts.schemas import AccountCreate
from app.accounts.service import AccountService
from app.affectations.service import AffectationService
from app.core.pagination import PaginationParams
from app.users.models import RoleName, User
from app.users.service import UserService


class AccountServiceImpl(AccountService):
    def __init__(
        self,
        repo: AccountRepository,
        user_service: UserService,
        affectation_service: AffectationService,
    ):
        self.repo = repo
        self.user_service = user_service
        self.affectation_service = affectation_service


    def _visible_owner_ids(self, user: User) -> list[int] | None:
        role = user.role.nom
        if role == RoleName.ADMIN:
            return None
        if role == RoleName.CLIENT:
            return [user.id]
        return self.affectation_service.get_client_ids(user.id)

    def _check_access(self, user: User, compte: Compte) -> None:
        owner_ids = self._visible_owner_ids(user)
        if owner_ids is not None and compte.id_user not in owner_ids:
            raise AccountAccessDeniedException()

    def _generate_number(self) -> str:
        while True:
            numero = "MA" + "".join(str(secrets.randbelow(10)) for _ in range(12))
            if not self.repo.number_exists(numero):
                return numero


    def create_account(self, current_user: User, data: AccountCreate) -> Compte:
        owner = self.user_service.get_user(data.id_user)
        if owner.role.nom != RoleName.CLIENT:
            raise NotAClientException()
        owner_ids = self._visible_owner_ids(current_user)
        if owner_ids is not None and owner.id not in owner_ids:
            raise AccountAccessDeniedException()
        if self.repo.get_by_owner_and_type(owner.id, data.type_compte):
            raise AccountAlreadyExistsException()

        compte = Compte(
            numero_compte=self._generate_number(),
            solde=Decimal("0.00"),  # solde initial à zéro
            type_compte=data.type_compte,
            statut=AccountStatus.ACTIF,
            id_user=owner.id,
        )
        self.repo.add(compte)
        self.repo.commit()
        return compte

    def get_account(self, current_user: User, account_id: int) -> Compte:
        compte = self.repo.get_by_id(account_id)
        if compte is None:
            raise AccountNotFoundException()
        self._check_access(current_user, compte)
        return compte

    def list_accounts(self, current_user, pagination: PaginationParams, q, type_compte,
                      statut, sort_by, order):
        owner_ids = self._visible_owner_ids(current_user)
        return self.repo.search(pagination, owner_ids, q, type_compte, statut, sort_by, order)

    def set_status(self, current_user: User, account_id: int, statut: AccountStatus) -> Compte:
        compte = self.get_account(current_user, account_id)
        compte.statut = statut
        self.repo.commit()
        return compte


    def get_visible_account_ids(self, current_user: User) -> list[int] | None:
        owner_ids = self._visible_owner_ids(current_user)
        if owner_ids is None:
            return None
        return self.repo.ids_by_owner_ids(owner_ids)

    def lock_account(self, account_id: int) -> Compte:
        compte = self.repo.get_for_update(account_id)
        if compte is None:
            raise AccountNotFoundException()
        return compte

    def ensure_active(self, compte: Compte) -> None:
        if compte.statut == AccountStatus.BLOQUE:
            raise AccountBlockedException(f"Le compte {compte.numero_compte} est bloqué")

    def debit(self, compte: Compte, montant: Decimal) -> None:
        self.ensure_active(compte)
        if compte.solde < montant:
            raise InsufficientFundsException()
        compte.solde -= montant

    def credit(self, compte: Compte, montant: Decimal) -> None:
        self.ensure_active(compte)
        compte.solde += montant