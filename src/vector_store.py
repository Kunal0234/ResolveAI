
import chromadb
from src.embeddings import generate_embeddings

# Create a persistent ChromaDB client
chroma_client = chromadb.PersistentClient(
    path="data/chroma_db"
)

# Create or get the collection
collection = chroma_client.get_or_create_collection(
    name="support_knowledge"
)


def store_chunks(chunks, source, category):

    embeddings = generate_embeddings(chunks)

    ids = [
        f"{source}_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {
            "source": source,
            "category": category,
            "chunk_index": i
        }
        for i in range(len(chunks))
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print(f"Stored {len(chunks)} chunks from {source}")



if __name__ == "__main__":
    sample_chunks = [
        "Refunds are processed within 5 business days.",
        "Customers can reset their passwords using email.",
        "Duplicate payments are reviewed by the billing team."
    ]

    store_chunks(sample_chunks, "test_support.txt")

    print("Total documents stored:", collection.count())
