import uuid
from typing import TypedDict


class TopicRecord(TypedDict):
    id: str
    name: str
    files: list[str]


TOPICS: dict[str, TopicRecord] = {}


def create_topic(name: str) -> TopicRecord:
    normalized_name = name.strip()
    topic_id = str(uuid.uuid4())

    topic: TopicRecord = {
        "id": topic_id,
        "name": normalized_name,
        "files": [],
    }
    TOPICS[topic_id] = topic
    return topic


def list_topics() -> list[TopicRecord]:
    return list(TOPICS.values())


def get_topic(topic_id: str) -> TopicRecord | None:
    return TOPICS.get(topic_id)


def add_files_to_topic(topic_id: str, filenames: list[str]) -> TopicRecord:
    topic = get_topic(topic_id)
    if topic is None:
        raise ValueError("Topic not found")

    existing = set(topic["files"])
    for filename in filenames:
        if filename not in existing:
            topic["files"].append(filename)

    return topic