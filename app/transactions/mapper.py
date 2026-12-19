from app.transactions.models import Transaction
from app.transactions.schemas import TransactionResponse


def to_response(tx: Transaction) -> TransactionResponse:
    id_compte = None
    source = destination = None
    if tx.depot:
        id_compte = tx.depot.id_compte
    elif tx.retrait:
        id_compte = tx.retrait.id_compte
    elif tx.virement:
        source = tx.virement.id_compte_source
        destination = tx.virement.id_compte_destination

    return TransactionResponse(
        id=tx.id,
        type=tx.type,
        montant=tx.montant,
        date=tx.date,
        motif=tx.motif,
        id_compte=id_compte,
        id_compte_source=source,
        id_compte_destination=destination,
    )