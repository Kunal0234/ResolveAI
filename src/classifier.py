
import os
from groq import Groq
from dotenv import load_dotenv
import json

load_dotenv()

def classify_ticket(ticket_text):

    client = Groq(
        api_key=os.getenv("GROQ_API_KEY")
    )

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
                        "enum": ["Billing", "Technical", "Account", "Shipping", "Other"]
                    },
                    "urgency": {
                        "type": "string",
                        "enum": ["Low", "Medium", "High", "Critical"]
                    },
                    "summary": {
                        "type": "string"
                    }
                },
                "required": ["category", "urgency", "summary"],
                "additionalProperties": False
            }
        }
    }

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "Act as a customer support ticket classifier. Classify the ticket accurately and return the required fields."
            },
            {
                "role": "user",
                "content": ticket_text
            }
        ],
        model="openai/gpt-oss-120b",
        response_format=response_format
    )

    response = json.loads(
        chat_completion.choices[0].message.content
    )

    return response


ticket = "I paid for my subscription but my account still shows the free plan."

result = classify_ticket(ticket)

print(result)
