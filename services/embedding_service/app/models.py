from pydantic import BaseModel
from typing import List

class EmbedRequest(BaseModel):
    id: str
    text: str

class EmbedResponse(BaseModel):
    id: str
    embedding: List[float]

class EmbedErrorResponse(BaseModel):
    id: str
    error: str

class ChatRequest(BaseModel):
    user_id: str
    query: str
    k: int