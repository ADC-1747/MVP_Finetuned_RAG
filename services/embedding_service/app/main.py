from fastapi import FastAPI
from .routes import embed, chat, bulk_embed, chat

app = FastAPI(title="Embedding Service")

# Register routers
app.include_router(embed.router, prefix="/embed", tags=["Embeddings"])
app.include_router(bulk_embed.router, prefix="/bulk_embed", tags=["Bulk Embeddings"])
app.include_router(chat.router, prefix="/chat", tags=["QnA Chat"])
# app.include_router(chat.router, prefix="/chat", tags=["LLM"])

@app.get("/")
def root():
    return {"message": "Backend Service is running"}
