from fastapi import APIRouter, HTTPException

from app.models.chat import AskRequest, AskResponse
from app.services.openai_client import generate_answer

router = APIRouter(tags=["chat"])


@router.post("/ask", response_model=AskResponse)
def ask_question(payload: AskRequest) -> AskResponse:
    try:
        answer = generate_answer(payload.question)
        return AskResponse(answer=answer)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"OpenAI request failed: {exc}") from exc