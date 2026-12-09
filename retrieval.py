from vector_store import embedding_model, collection


def retrieve_chunks(question, top_k=3):
    if collection.count() == 0:
        return []

    query_embedding = embedding_model.encode(
        [question],
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    chunks = []

    for text, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        chunks.append({
            "text": text,
            "page": metadata["page"],
            "source": metadata["source"],
            "score": round(1 - distance, 4)
        })

    return chunks


if __name__ == "__main__":
    question = "What is CloudDesk Pro?"

    print(f"Question: {question}")

    chunks = retrieve_chunks(question)

    for index, chunk in enumerate(chunks, start=1):
        print(f"\n--- Retrieved Chunk {index} ---")
        print(f"Page: {chunk['page']}")
        print(f"Source: {chunk['source']}")
        print(f"Similarity: {chunk['score']}")
        print(chunk["text"])