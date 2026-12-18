from app.accounts.models import Compte
from app.accounts.schemas import AccountResponse


def to_response(c: Compte) -> AccountResponse:
    return AccountResponse(
        id=c.id,
        numero_compte=c.numero_compte,
        solde=c.solde,
        type_compte=c.type_compte,
        statut=c.statut,
        date_ouverture=c.date_ouverture,
        id_user=c.id_user,
    )