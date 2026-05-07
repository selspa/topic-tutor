from typing import Annotated

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.models.topic import TopicCreateRequest, TopicResponse
from app.services.topic_service import create_topic, get_topic, list_topics
from app.services.upload_service import save_uploaded_file

router = APIRouter(prefix="/topics", tags=["topics"])


@router.post("", response_model=TopicResponse, status_code=status.HTTP_201_CREATED)
def create_topic_endpoint(payload: TopicCreateRequest) -> TopicResponse:
    topic = create_topic(payload.name)
    return TopicResponse(**topic)


@router.get("", response_model=list[TopicResponse])
def list_topics_endpoint() -> list[TopicResponse]:
    topics = list_topics()
    return [TopicResponse(**topic) for topic in topics]


@router.post("/{topic_id}/upload", response_model=TopicResponse)
async def upload_file_endpoint(
    topic_id: str,
    file: Annotated[UploadFile, File(...)],
) -> TopicResponse:
    topic = get_topic(topic_id)
    if topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")

    try:
        updated_topic = await save_uploaded_file(topic_id=topic_id, file=file)
        return TopicResponse(**updated_topic)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"File upload failed: {exc}") from exc