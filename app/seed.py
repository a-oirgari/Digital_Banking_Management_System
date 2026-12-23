from sqlalchemy import select

from app.auth.security import hash_password
from app.core.config import settings
from app.core.database import SessionLocal
from app.users.models import Role, RoleName, User, UserStatus


def seed() -> None:
    if not settings.ADMIN_PASSWORD:
        raise SystemExit("ADMIN_PASSWORD est vide : renseigne-le dans le fichier .env")

    with SessionLocal() as db:
        roles: dict[RoleName, Role] = {}
        for name in RoleName:
            role = db.scalar(select(Role).where(Role.nom == name))
            if role is None:
                role = Role(nom=name)
                db.add(role)
            roles[name] = role
        db.flush()

        email = settings.ADMIN_EMAIL.lower()
        admin = db.scalar(select(User).where(User.email == email))
        if admin is None:
            db.add(
                User(
                    nom="Admin",
                    prenom="Super",
                    email=email,
                    statut=UserStatus.ACTIF,
                    mot_de_passe_hash=hash_password(settings.ADMIN_PASSWORD),
                    role=roles[RoleName.ADMIN],
                )
            )
        elif admin.mot_de_passe_hash is None:
            admin.mot_de_passe_hash = hash_password(settings.ADMIN_PASSWORD)
        db.commit()
        print(f"Seed terminé : 3 rôles + admin ({email})")


if __name__ == "__main__":
    seed()