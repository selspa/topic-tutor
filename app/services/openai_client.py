from openai import OpenAI

from app.core.config import get_settings


def get_openai_client() -> OpenAI:
    settings = get_settings()
    return OpenAI(api_key=settings.openai_api_key)


def generate_answer(question: str) -> str:
    settings = get_settings()
    client = get_openai_client()

    response = client.responses.create(
        model=settings.openai_model,
        input=[
            {
                "role": "system",
                "content": (
                    "You are a helpful AI engineering tutor. "
                    "Give concise, clear, beginner-friendly answers."
                ),
            },
            {
                "role": "user",
                "content": question,
            },
        ],
    )

    return response.output_text.strip()