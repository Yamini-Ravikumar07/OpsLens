import chromadb
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(
    name="opslens_documents"
)
def store_embeddings(chunks, embeddings, document_id):
    ids = [f"{document_id}_{i}" for i in range(len(chunks))]
    metadatas = [{"document_id": document_id, "chunk_index": i}
        for i in range(len(chunks))]

    collection.upsert(
        ids=ids,
        embeddings=embeddings.tolist(),
        documents=chunks,
        metadatas=metadatas)

    return len(ids)