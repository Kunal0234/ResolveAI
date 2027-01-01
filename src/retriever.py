
from src.embeddings import generate_embeddings
from src.vector_store import collection

RETRIEVAL_THRESHOLD = 1.5


def retrieve_chunks(query, top_k=3, category=None):
    query_embedding = generate_embeddings([query])

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k,
        where={"category": category} if category else None
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    if not documents or not distances:
        print("No relevant information found.")
        return None

    best_distance = min(distances)


    if best_distance > RETRIEVAL_THRESHOLD:
        print("No sufficiently relevant information found.")
        return None

    for i in range(len(documents)):
        print(f"\nResult {i + 1}")
        print(f"Source: {metadatas[i]['source']}")
        print(f"Category: {metadatas[i]['category']}")
        print(f"Distance: {distances[i]}")
        print(f"Content: {documents[i]}")

    return results


if __name__ == "__main__":

    print("\n--- Relevant: Billing ---")
    retrieve_chunks("Why was I charged twice?", category="billing")

    print("\n--- Relevant: Refunds ---")
    retrieve_chunks("How long does a refund take?", category="refunds")

    print("\n--- Relevant: Shipping ---")
    retrieve_chunks("My package has not arrived.")

    print("\n--- Unrelated: Python ---")
    retrieve_chunks("Explain Python inheritance.")

    print("\n--- Unrelated: Cricket ---")
    retrieve_chunks("Who won yesterday's cricket match?")
