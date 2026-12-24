from fastapi import APIRouter

from app.assistant import mapper
from app.assistant.dependencies import AssistantServiceDep
from app.assistant.schemas import AskRequest, AskResponse
from app.users.dependencies import CurrentUser

router = APIRouter(prefix="/assistant", tags=["Assistant"])


@router.post("/ask", response_model=AskResponse)
def ask(data: AskRequest, current_user: CurrentUser, service: AssistantServiceDep):
    return mapper.to_response(service.ask(current_user, data.question))