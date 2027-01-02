from src.llm_client import call_llm
from src.escalation import needs_escalation


def format_context(retrieved_results):
    if not retrieved_results:
        return "No relevant context found."

    documents = retrieved_results["documents"][0]
    metadatas = retrieved_results["metadatas"][0]

    context = []

    for i, document in enumerate(documents):
        source = metadatas[i]["source"]
        category = metadatas[i]["category"]

        formatted_chunk = f"""
Source: {source}
Category: {category}
Content: {document}
"""
        context.append(formatted_chunk)

    return "\n\n".join(context)


def build_prompt(question, context):

    prompt = f"""
    You are a helpful customer support assistant for NovaCart.

    Answer the customer's question using only the information
    provided in the context.

    Do not make up information or assume anything.
    If the context does not contain enough information,
    politely tell the customer that you don't have enough information
    to answer their question.

    Keep your answer clear, polite, and professional.

    CONTEXT:
    {context}

    CUSTOMER QUESTION:
    {question}

    ANSWER:
    """

    return prompt


def generate_answer(question, retrieved_results, provider="groq"):

   
    if not retrieved_results:
        return {
            "answer": None,
            "needs_human": True,
            "reason": "No relevant information was retrieved."
        }

   
    distances = retrieved_results.get("distances")

    if not distances or not distances[0]:
        return {
            "answer": None,
            "needs_human": True,
            "reason": "Retrieval distances are unavailable."
        }

   
    best_distance = min(distances[0])

   
    if needs_escalation(best_distance):
        return {
            "answer": None,
            "needs_human": True,
            "reason": f"Low retrieval relevance. Best distance: {best_distance:.3f}"
        }

    
    context = format_context(retrieved_results)

    
    prompt = build_prompt(question, context)

    
    answer = call_llm(prompt, provider=provider)

    
    return {
        "answer": answer,
        "needs_human": False,
        "reason": None
    }