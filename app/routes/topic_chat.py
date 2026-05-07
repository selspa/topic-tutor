from fastapi import APIRouter, HTTPException

from app.models.topic_chat import TopicAskRequest, TopicAskResponse
from app.services.topic_chat_service import ask_topic_question
from app.services.topic_service import get_topic

router = APIRouter(prefix="/topics", tags=["topic-chat"])


@router.post("/{topic_id}/ask", response_model=TopicAskResponse)
def ask_topic_question_endpoint(
    topic_id: str,
    payload: TopicAskRequest,
) -> TopicAskResponse:
    topic = get_topic(topic_id)
    if topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")

    try:
        answer, sources = ask_topic_question(topic_id=topic_id, question=payload.question)
        return TopicAskResponse(answer=answer, sources=sources)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Topic question failed: {exc}") from exc