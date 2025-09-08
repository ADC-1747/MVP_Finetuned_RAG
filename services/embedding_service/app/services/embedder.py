from sentence_transformers import SentenceTransformer

# Load the model once at startup
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_embedding(text: str):
    # Returns the embedding vector as a list
    embedding = model.encode(text, convert_to_numpy=True)
    return embedding.tolist()
