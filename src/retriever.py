from src.embeddings import generate_embeddings
from src.vector_store import collection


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

    if not documents:
        print("No documents retrieved.")
        return None

    best_distance = min(distances)

    print(f"Best cosine distance: {best_distance}")

    for i in range(len(documents)):
        print(f"\nResult {i + 1}")
        print(f"Source: {metadatas[i]['source']}")
        print(f"Category: {metadatas[i]['category']}")
        print(f"Distance: {distances[i]}")
        print(f"Content: {documents[i]}")

    return results


if __name__ == "__main__":

    test_queries = [
        "Why was I charged twice?",
        "How long does a refund take?",
        "My package has not arrived.",
        "Explain Python inheritance.",
        "Who won yesterday's cricket match?"
    ]

    for query in test_queries:
        print(f"\n{'=' * 60}")
        print(f"QUERY: {query}")
        print('=' * 60)

        retrieve_chunks(query)
