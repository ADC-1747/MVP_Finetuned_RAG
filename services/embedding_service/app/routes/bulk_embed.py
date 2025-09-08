from fastapi import APIRouter
from ..models import EmbedRequest, EmbedResponse, EmbedErrorResponse
from ..services.embedder import get_embedding
from typing import List, Union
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

@router.post("/", response_model=List[Union[EmbedResponse, EmbedErrorResponse]])
def bulk_embed(req: List[EmbedRequest]):
    bulk_embeddings = []
    for doc in req:
        embedding_vector = get_embedding(doc.text)
        document = {
        "id": doc.id,
        "embedding": embedding_vector,
        "text": doc.text
        }
        try:
            result = mdb_collection.insert_one(document)
            bulk_embeddings.append(EmbedResponse(id=doc.id, embedding=embedding_vector))
            print("Inserted document ID:", result.inserted_id)
        except Exception as e:
            print(f"Error while upsertion: {e}")
            bulk_embeddings.append(EmbedErrorResponse(id=doc.id, error=str(e)))
    return bulk_embeddings
