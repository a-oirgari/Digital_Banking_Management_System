from sqlalchemy import select

from app.core.database import SessionLocal
from app.users.models import Role, RoleName, User, UserStatus


def seed() -> None:
    with SessionLocal() as db:
        roles: dict[RoleName, Role] = {}
        for name in RoleName:
            role = db.scalar(select(Role).where(Role.nom == name))
            if role is None:
                role = Role(nom=name)
                db.add(role)
            roles[name] = role
        db.flush()

        if db.scalar(select(User).where(User.email == "admin@finbank.ma")) is None:
            db.add(
                User(
                    nom="Admin",
                    prenom="Super",
                    email="admin@finbank.ma",
                    statut=UserStatus.ACTIF,
                    role=roles[RoleName.ADMIN],
                )
            )
        db.commit()
        print("Seed terminé : 3 rôles + admin (id=1)")


if __name__ == "__main__":
    seed()