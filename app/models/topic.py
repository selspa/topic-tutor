from pydantic import BaseModel, Field


class TopicCreateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=200, description="Topic name")


class TopicResponse(BaseModel):
    id: str
    name: str
    files: list[str]