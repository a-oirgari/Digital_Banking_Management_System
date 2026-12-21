from app.core.pagination import PaginationParams
from app.users.exceptions import (
    EmailAlreadyUsedException,
    InvalidRoleException,
    UserNotFoundException,
)
from app.users.models import RoleName, User, UserStatus
from app.users.repository import UserRepository
from app.users.schemas import UserCreate, UserUpdate
from app.users.service import UserService
from app.auth.security import hash_password


class UserServiceImpl(UserService):
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def get_user(self, user_id: int) -> User:
        user = self.repo.get_by_id(user_id)
        if user is None:
            raise UserNotFoundException()
        return user

    def create_user(self, data: UserCreate) -> User:
        if data.role == RoleName.ADMIN:
            raise InvalidRoleException()
        email = data.email.lower()
        if self.repo.get_by_email(email):
            raise EmailAlreadyUsedException()
        role = self.repo.get_role_by_name(data.role)
        user = User(
            nom=data.nom,
            prenom=data.prenom,
            email=email,
            mot_de_passe_hash=hash_password(data.mot_de_passe),
            role=role,
        )
        self.repo.add(user)
        self.repo.commit()
        return user

    def update_user(self, user_id: int, data: UserUpdate) -> User:
        user = self.get_user(user_id)
        changes = data.model_dump(exclude_unset=True)
        if "email" in changes and changes["email"] is not None:
            new_email = changes["email"].lower()
            existing = self.repo.get_by_email(new_email)
            if existing and existing.id != user.id:
                raise EmailAlreadyUsedException()
            changes["email"] = new_email
        for field, value in changes.items():
            if value is not None:
                setattr(user, field, value)
        self.repo.commit()
        return user

    def set_status(self, user_id: int, statut: UserStatus) -> User:
        user = self.get_user(user_id)
        user.statut = statut
        self.repo.commit()
        return user

    def list_users(self, pagination, q=None, role=None, statut=None, ids=None,
                   sort_by="id", order="asc") -> tuple[list[User], int]:
        return self.repo.search(pagination, q, role, statut, ids, sort_by, order)

    def get_user_by_email(self, email: str) -> User | None:
        return self.repo.get_by_email(email.lower())