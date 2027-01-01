
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def generate_embeddings(chunks):
    embeddings = model.encode(chunks)
    return embeddings


if __name__ == "__main__":
    chunks = [
        "Refunds are processed within 5 business days.",
        "Customers can reset their passwords using email.",
        "Duplicate payments are reviewed by the billing team."
    ]

    embeddings = generate_embeddings(chunks)

    print("Number of embeddings:", len(embeddings))
    print("Embedding dimensions:", embeddings.shape)
    print("First embedding:", embeddings[0])
