import json

from src.llm_client import call_llm
from src.cache import generate_cache_key, get_cache, save_cache

from src.config import GROQ_MODEL, GEMINI_MODEL


ALLOWED_CATEGORIES = [
    "Billing",
    "Technical",
    "Account",
    "Shipping",
    "Other"
]

ALLOWED_URGENCIES = [
    "Low",
    "Medium",
    "High",
    "Critical"
]


# Groq JSON schema
GROQ_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "ticket_classification",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "enum": ALLOWED_CATEGORIES
                },
                "urgency": {
                    "type": "string",
                    "enum": ALLOWED_URGENCIES
                },
                "summary": {
                    "type": "string"
                }
            },
            "required": [
                "category",
                "urgency",
                "summary"
            ],
            "additionalProperties": False
        }
    }
}


# Gemini response schema
GEMINI_RESPONSE_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "category": {
            "type": "STRING",
            "enum": ALLOWED_CATEGORIES
        },
        "urgency": {
            "type": "STRING",
            "enum": ALLOWED_URGENCIES
        },
        "summary": {
            "type": "STRING"
        }
    },
    "required": [
        "category",
        "urgency",
        "summary"
    ]
}


def validate_classification(data):

    required_fields = {"category", "urgency", "summary"}

    if not isinstance(data, dict):
        raise ValueError("Classification must be a JSON object")

    if set(data.keys()) != required_fields:
        raise ValueError("Classification contains missing or unexpected fields")

    if data["category"] not in ALLOWED_CATEGORIES:
        raise ValueError(f"Invalid category: {data['category']}")

    if data["urgency"] not in ALLOWED_URGENCIES:
        raise ValueError(f"Invalid urgency: {data['urgency']}")

    if not isinstance(data["summary"], str) or not data["summary"].strip():
        raise ValueError("Summary must be a non-empty string")

    return data


def classify_ticket(ticket_text, provider="groq"):

    if provider == "groq":
        model = GROQ_MODEL
    elif provider == "gemini":
        model = GEMINI_MODEL
    else:
        raise ValueError(f"Unsupported provider: {provider}")

    cache_key = generate_cache_key(
        ticket_text,
        provider,
        model
    )

    cached_result = get_cache(cache_key)

    if cached_result is not None:
        print("Cache hit! Returning saved result.")
        return cached_result

    print("Cache miss! Calling LLM...")

    prompt = f"""
    Act as a customer support ticket classifier.

    Classify the following ticket.

    Categories: Billing, Technical, Account, Shipping, Other.

    Urgency: Low, Medium, High, Critical.

    Return category, urgency and summary.

    Ticket:
    {ticket_text}
    """

    result = call_llm(
        prompt,
        provider=provider,
        response_format=GROQ_RESPONSE_FORMAT,
        response_schema=GEMINI_RESPONSE_SCHEMA
    )

    try:
        classification = json.loads(result)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError("LLM returned invalid JSON") from exc

    # Validate before caching
    classification = validate_classification(classification)

    save_cache(cache_key, classification)

    print("Result saved in cache.")

    return classification


if __name__ == "__main__":

    ticket = "I paid for my subscription but my account still shows the free plan."

    print("Gemini result:")
    print(classify_ticket(ticket, provider="gemini"))