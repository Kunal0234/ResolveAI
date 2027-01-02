from tenacity import (
    retry,
    wait_exponential,
    stop_after_attempt,
    retry_if_exception_type
)

from groq import RateLimitError

from src.config import (
    groq_client,
    gemini_client,
    GROQ_MODEL,
    GEMINI_MODEL
)


# Groq retry
@retry(
    wait=wait_exponential(multiplier=1, min=1, max=8),
    stop=stop_after_attempt(4),
    retry=retry_if_exception_type(RateLimitError),
    reraise=True
)
def call_with_retry(api_call):
    return api_call()


def call_llm(
    prompt,
    provider="groq",
    response_format=None,
    response_schema=None
):

    if provider == "groq":

        response = call_with_retry(
            lambda: groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                response_format=response_format
            )
        )

        return response.choices[0].message.content

    elif provider == "gemini":

        if response_schema:
            config = {
                "response_mime_type": "application/json",
                "response_schema": response_schema
            }
        else:
            config = None

        response = gemini_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
            config=config
        )

        return response.text
   
    else:
        raise ValueError(f"Unsupported provider: {provider}")


if __name__ == "__main__":

    prompt = "Explain RAG in two simple sentences."

    print("Testing Groq:")
    print(call_llm(prompt, provider="groq"))

    print("\nTesting Gemini:")
    print(call_llm(prompt, provider="gemini"))