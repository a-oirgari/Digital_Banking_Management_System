from pydantic import BaseModel, EmailStr, Field

from app.users.models import RoleName, UserStatus


class UserCreate(BaseModel):
    nom: str = Field(min_length=1, max_length=100)
    prenom: str = Field(min_length=1, max_length=100)
    email: EmailStr
    mot_de_passe: str = Field(min_length=8, max_length=72)
    role: RoleName


class UserUpdate(BaseModel):
    nom: str | None = Field(default=None, min_length=1, max_length=100)
    prenom: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None


class UserResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    statut: UserStatus
    role: RoleName