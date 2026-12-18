import logging
from datetime import UTC, datetime

from app.accounts.exceptions import AccountAccessDeniedException
from app.accounts.models import Compte
from app.accounts.rules import ACCOUNT_RULES
from app.accounts.service import AccountService
from app.core.pagination import PaginationParams
from app.transactions.exceptions import (
    DailyLimitExceededException,
    SameAccountTransferException,
    TransferNotAllowedException,
    WithdrawalLimitExceededException,
)
from app.transactions.models import Depot, Retrait, Transaction, TransactionType, Virement
from app.transactions.repository import TransactionRepository
from app.transactions.schemas import OperationRequest, TransactionFilters, TransferRequest
from app.transactions.service import TransactionService
from app.users.models import User

logger = logging.getLogger(__name__)


class TransactionServiceImpl(TransactionService):
    def __init__(self, repo: TransactionRepository, account_service: AccountService):
        self.repo = repo
        self.account_service = account_service

    def _lock_own_account(self, user: User, account_id: int) -> Compte:

        compte = self.account_service.lock_account(account_id)
        if compte.id_user != user.id:
            raise AccountAccessDeniedException()
        return compte


    def deposit(self, user: User, account_id: int, data: OperationRequest) -> Transaction:
        try:
            compte = self._lock_own_account(user, account_id)
            self.account_service.credit(compte, data.montant)

            tx = Transaction(type=TransactionType.DEPOT, montant=data.montant, motif=data.motif)
            tx.depot = Depot(id_compte=compte.id)
            self.repo.add(tx)

            self.repo.commit()
        except Exception:
            self.repo.rollback()
            raise
        logger.info("DEPOT %s MAD sur le compte %s (user %s)", data.montant, compte.id, user.id)
        return tx


    def withdraw(self, user: User, account_id: int, data: OperationRequest) -> Transaction:
        try:
            compte = self._lock_own_account(user, account_id)
            self.account_service.ensure_active(compte)

            rules = ACCOUNT_RULES[compte.type_compte]
            if data.montant > rules.max_par_retrait:
                raise WithdrawalLimitExceededException(
                    f"Retrait maximum par opération : {rules.max_par_retrait} MAD "
                    f"pour un compte {compte.type_compte.value}"
                )

            debut_jour = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
            deja_retire = self.repo.sum_withdrawals_since(compte.id, debut_jour)
            if deja_retire + data.montant > rules.max_par_jour:
                raise DailyLimitExceededException(
                    f"Plafond journalier : {rules.max_par_jour} MAD "
                    f"(déjà retiré aujourd'hui : {deja_retire} MAD)"
                )

            self.account_service.debit(compte, data.montant)

            tx = Transaction(type=TransactionType.RETRAIT, montant=data.montant, motif=data.motif)
            tx.retrait = Retrait(id_compte=compte.id)
            self.repo.add(tx)

            self.repo.commit()
        except Exception:
            self.repo.rollback()
            raise
        logger.info("RETRAIT %s MAD sur le compte %s (user %s)", data.montant, compte.id, user.id)
        return tx


    def transfer(self, user: User, data: TransferRequest) -> Transaction:
        if data.id_compte_source == data.id_compte_destination:
            raise SameAccountTransferException()
        try:

            locked = {
                account_id: self.account_service.lock_account(account_id)
                for account_id in sorted([data.id_compte_source, data.id_compte_destination])
            }
            source = locked[data.id_compte_source]
            destination = locked[data.id_compte_destination]

            if source.id_user != user.id:
                raise AccountAccessDeniedException()
            if destination.id_user != source.id_user:
                raise TransferNotAllowedException()

            self.account_service.debit(source, data.montant)
            self.account_service.credit(destination, data.montant)

            tx = Transaction(type=TransactionType.VIREMENT, montant=data.montant, motif=data.motif)
            tx.virement = Virement(
                id_compte_source=source.id, id_compte_destination=destination.id
            )
            self.repo.add(tx)

            self.repo.commit()
        except Exception:
            self.repo.rollback()
            raise
        logger.info(
            "VIREMENT %s MAD du compte %s vers %s (user %s)",
            data.montant, source.id, destination.id, user.id,
        )
        return tx


    def list_transactions(self, user: User, pagination: PaginationParams,
                          filters: TransactionFilters):
        if filters.account_id is not None:
            self.account_service.get_account(user, filters.account_id)
            account_ids = [filters.account_id]
        else:
            account_ids = self.account_service.get_visible_account_ids(user)
        return self.repo.search(pagination, account_ids, filters)