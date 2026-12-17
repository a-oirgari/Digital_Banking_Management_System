from sqlalchemy import select
from sqlalchemy.orm import Session

from app.affectations.models import Affectation


class AffectationRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_client(self, client_id: int) -> Affectation | None:
        return self.db.scalar(select(Affectation).where(Affectation.id_client == client_id))

    def get_client_ids(self, manager_id: int) -> list[int]:
        stmt = select(Affectation.id_client).where(Affectation.id_gestionnaire == manager_id)
        return list(self.db.scalars(stmt))

    def exists(self, manager_id: int, client_id: int) -> bool:
        stmt = select(Affectation.id).where(
            Affectation.id_gestionnaire == manager_id, Affectation.id_client == client_id
        )
        return self.db.scalar(stmt) is not None

    def add(self, affectation: Affectation) -> Affectation:
        self.db.add(affectation)
        self.db.flush()
        return affectation

    def commit(self) -> None:
        self.db.commit()