from datetime import datetime
from pydantic import BaseModel

class AffectationRequest(BaseModel):
    id_gestionnaire: int

class AffectationResponse(BaseModel):
    id: int
    id_client: int
    id_gestionnaire: int
    date_affectation: datetime