from sentence_transformers import SentenceTransformer
model = None

def generate_embeddings(chunks):
    global model
    if model is None:
        model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(chunks,convert_to_numpy=True,show_progress_bar=True)

    return embeddings