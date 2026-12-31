import json
from dotenv import load_dotenv
from src.llm_client import call_llm
from src.cache import generate_cache_key, get_cache, save_cache
load_dotenv()


def classify_ticket(ticket_text, provider="groq"):

    cache_key = generate_cache_key(ticket_text, provider)

    cached_result = get_cache(cache_key)

    if cached_result is not None:
        print("Cache hit! Returning saved result.")
        return cached_result

    print("Cache miss! Calling LLM...")

    response_format = {
        "type": "json_schema",
        "json_schema": {
            "name": "ticket_classification",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "enum": [
                            "Billing", "Technical", "Account",
                            "Shipping", "Other"
                        ]
                    },
                    "urgency": {
                        "type": "string",
                        "enum": [
                            "Low", "Medium", "High", "Critical"
                        ]
                    },
                    "summary": {"type": "string"}
                },
                "required": ["category", "urgency", "summary"],
                "additionalProperties": False
            }
        }
    }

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
        response_format=response_format
    )

    classification = json.loads(result)

    save_cache(cache_key, classification)

    print("Result saved in cache.")

    return classification


if __name__ == "__main__":

    ticket = "I paid for my subscription but my account still shows the free plan."

    print("Gemini result:")
    print(classify_ticket(ticket, provider="gemini"))


# ticket = "I paid for my subscription but my account still shows the free plan."

# result = classify_ticket(ticket)

# print(result)
