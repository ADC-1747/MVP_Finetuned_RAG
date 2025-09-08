from fastapi import APIRouter
from ..models import EmbedRequest, EmbedResponse
from ..services.embedder import get_embedding
from ..services.vectorDB import mdb_collection
router = APIRouter()


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50):
    """
    Splits text into chunks of chunk_size with optional overlap.
    """
    chunks = []
    start = 0
    text_length = len(text)
    while start < text_length:
        end = min(start + chunk_size, text_length)
        chunks.append(text[start:end])
        start += chunk_size - overlap  # move start forward but keep some overlap
    return chunks

@router.post("/", response_model=EmbedResponse)
def embed(req: EmbedRequest):
    embedding_vector = get_embedding(req.text)
    document = {
    "id": req.id,
    "embedding": embedding_vector,
    "text": req.text 
    }
    result = mdb_collection.insert_one(document)
    print("Inserted document ID:", result.inserted_id)

    return EmbedResponse(id=req.id, embedding=embedding_vector)
