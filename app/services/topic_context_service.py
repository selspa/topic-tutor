from pathlib import Path

from app.core.config import get_settings
from app.services.topic_service import get_topic


def get_topic_directory(topic_id: str) -> Path:
    settings = get_settings()
    return Path(settings.storage_dir) / topic_id


def load_topic_text_context(topic_id: str) -> tuple[str, list[str]]:
    topic = get_topic(topic_id)
    if topic is None:
        raise ValueError("Topic not found")

    topic_dir = get_topic_directory(topic_id)
    if not topic_dir.exists() or not topic_dir.is_dir():
        raise ValueError("No uploaded files found for this topic")

    text_parts: list[str] = []
    source_filenames: list[str] = []

    for file_path in sorted(topic_dir.glob("*.txt")):
        try:
            content = file_path.read_text(encoding="utf-8").strip()
        except UnicodeDecodeError:
            content = file_path.read_text(encoding="latin-1").strip()

        if not content:
            continue

        source_filenames.append(file_path.name)
        text_parts.append(f"FILE: {file_path.name}\n{content}")

    if not text_parts:
        raise ValueError("No readable .txt files found for this topic")

    combined_context = "\n\n---\n\n".join(text_parts)
    return combined_context, source_filenames
