import re
from pathlib import Path

from fastapi import UploadFile

from app.core.config import get_settings
from app.services.topic_service import add_files_to_topic, get_topic


def sanitize_filename(filename: str) -> str:
    cleaned = filename.strip().replace(" ", "_")
    cleaned = re.sub(r"[^A-Za-z0-9._-]", "", cleaned)
    return cleaned or "uploaded_file"


def ensure_topic_directory(topic_id: str) -> Path:
    settings = get_settings()
    topic_dir = Path(settings.storage_dir) / topic_id
    topic_dir.mkdir(parents=True, exist_ok=True)
    return topic_dir


async def save_uploaded_file(topic_id: str, file: UploadFile):
    topic = get_topic(topic_id)
    if topic is None:
        raise ValueError("Topic not found")

    if not file.filename:
        raise ValueError("Uploaded file must have a filename")

    topic_dir = ensure_topic_directory(topic_id)
    safe_name = sanitize_filename(file.filename)
    destination = topic_dir / safe_name

    content = await file.read()
    if not content:
        raise ValueError("Uploaded file is empty")

    with open(destination, "wb") as output_file:
        output_file.write(content)

    await file.close()

    return add_files_to_topic(topic_id, [safe_name])