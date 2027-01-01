from pathlib import Path
from src.chunker import chunk_text
from src.vector_store import store_chunks

folder = Path("data/knowledge_base")


def ingest_documents():

    if not folder.is_dir():
        print("Knowledge base folder does not exist!")
        return

    all_txt_files = list(folder.rglob("*.txt"))

    if not all_txt_files:
        print("No documents found!")
        return

    for file in all_txt_files:

        # Read document content
        content = file.read_text(encoding="utf-8")

        # Extract category from filename
        category = file.stem

        # Split document into chunks
        chunks = chunk_text(content)

        # Store chunks in ChromaDB
        store_chunks(chunks, file.name, category)

        print(f"Processed: {file.name}")
        print(f"Number of chunks: {len(chunks)}")


if __name__ == "__main__":
    ingest_documents()
