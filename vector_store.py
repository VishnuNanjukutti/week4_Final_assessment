from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer
from ingest_manual import load_and_chunk_pdf

BASE_DIR = Path(__file__).resolve().parent
CHROMA_PATH = BASE_DIR / "chroma_db"

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

collection = client.get_or_create_collection(
    name="product_manual",
    metadata={"hnsw:space": "cosine"}
)


def build_vector_store():
    chunks = load_and_chunk_pdf()

    if not chunks:
        print("No chunks available.")
        return

    texts = [chunk["text"] for chunk in chunks]

    embeddings = embedding_model.encode(
        texts,
        normalize_embeddings=True
    ).tolist()

    collection.upsert(
        ids=[chunk["id"] for chunk in chunks],
        documents=texts,
        embeddings=embeddings,
        metadatas=[chunk["metadata"] for chunk in chunks]
    )

    print(f"Embedding dimensions: {len(embeddings[0])}")
    print(f"Chunks stored in ChromaDB: {collection.count()}")


if __name__ == "__main__":
    build_vector_store()