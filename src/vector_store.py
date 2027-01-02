import chromadb
from src.embeddings import generate_embeddings

chroma_client = chromadb.PersistentClient(path="data/chroma_db")

collection = chroma_client.get_or_create_collection(
    name="support_knowledge",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, source, category):
    embeddings = generate_embeddings(chunks)

    ids = [f"{source}_{i}" for i in range(len(chunks))]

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
