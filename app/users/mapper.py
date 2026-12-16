from app.users.models import User
from app.users.schemas import UserResponse


def to_response(user: User) -> UserResponse:
    return UserResponse(
        id=user.id,
        nom=user.nom,
        prenom=user.prenom,
        email=user.email,
        statut=user.statut,
        role=user.role.nom,
    )