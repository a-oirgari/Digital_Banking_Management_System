from app.affectations.models import Affectation
from app.affectations.schemas import AffectationResponse

def to_response(a: Affectation) -> AffectationResponse:
    return AffectationResponse(
        id=a.id,
        id_client=a.id_client,
        id_gestionnaire=a.id_gestionnaire,
        date_affectation=a.date_affectation
    )

