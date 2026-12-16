from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.pagination import PaginationParams, apply_sort, paginate
from app.users.models import Role, RoleName, User, UserStatus


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int) -> User | None:
        return self.db.get(User, user_id)

    def get_by_email(self, email: str) -> User | None:
        return self.db.scalar(select(User).where(User.email == email))

    def get_role_by_name(self, name: RoleName) -> Role | None:
        return self.db.scalar(select(Role).where(Role.nom == name))

    def add(self, user: User) -> User:
        self.db.add(user)
        self.db.flush()
        return user

    def search(
        self,
        pagination: PaginationParams,
        q: str | None,
        role: RoleName | None,
        statut: UserStatus | None,
        ids: list[int] | None,
        sort_by: str,
        order: str,
    ) -> tuple[list[User], int]:
        stmt = select(User).join(User.role)
        if q:
            like = f"%{q}%"
            stmt = stmt.where(
                or_(User.nom.ilike(like), User.prenom.ilike(like), User.email.ilike(like))
            )
        if role:
            stmt = stmt.where(Role.nom == role)
        if statut:
            stmt = stmt.where(User.statut == statut)
        if ids is not None:
            stmt = stmt.where(User.id.in_(ids))
        stmt = apply_sort(stmt, User, sort_by, order)
        return paginate(self.db, stmt, pagination)

    def commit(self) -> None:
        self.db.commit()

    def rollback(self) -> None:
        self.db.rollback()