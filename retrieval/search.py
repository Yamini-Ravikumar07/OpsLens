from embeddings.embedder import generate_embeddings
from embeddings.vectore_store import collection

def search_documents(question, document_id, top_k=3):
    query_embedding = generate_embeddings([question])
    results = collection.query(query_embeddings=query_embedding.tolist(),n_results=top_k,where={"document_id": document_id})
    return results