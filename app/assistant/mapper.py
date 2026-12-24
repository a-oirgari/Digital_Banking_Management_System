from app.assistant.schemas import AskResponse


def to_response(answer: str) -> AskResponse:
    return AskResponse(answer=answer)