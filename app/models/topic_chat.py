from pydantic import BaseModel, Field


class TopicAskRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=4000, description="User question")


class TopicAskResponse(BaseModel):
    answer: str
    sources: list[str]