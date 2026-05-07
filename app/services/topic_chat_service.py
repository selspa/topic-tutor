from openai import OpenAI

from app.core.config import get_settings
from app.services.topic_context_service import load_topic_text_context


def get_openai_client() -> OpenAI:
    settings = get_settings()
    return OpenAI(api_key=settings.openai_api_key)


def ask_topic_question(topic_id: str, question: str) -> tuple[str, list[str]]:
    settings = get_settings()
    client = get_openai_client()

    context, source_filenames = load_topic_text_context(topic_id)

    response = client.responses.create(
        model=settings.openai_model,
        input=[
            {
                "role": "system",
                "content": (
                    "You are a grounded knowledge assistant. "
                    "Answer only using the provided topic documents. "
                    "If the answer is not contained in the documents, say: "
                    "'I don't know based on the uploaded files.' "
                    "Be concise and clear."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"TOPIC DOCUMENTS:\n\n{context}\n\n"
                    f"QUESTION:\n{question}"
                ),
            },
        ],
    )

    return response.output_text.strip(), source_filenames