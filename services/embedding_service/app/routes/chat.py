from fastapi import APIRouter
from ..models import ChatRequest
from ..services.embedder import get_embedding
from ..services.vectorDB import cosine_search
from ..services.llm import generate_answer
import time

router = APIRouter()

@router.post("/")
def chat(req: ChatRequest):
    start = time.perf_counter()

    # 1. Retrieve top-k similar docs
    result_list = cosine_search(req.query, req.k)
    context_list = [x['text'] for x in result_list]
    source_list = [x['id'] for x in result_list]

    # 2. Build context string
    context = "\n".join(context_list)

    # 3. Build prompt with Q/A markers
    prompt = (
        "You are an expert assistant. Provide concise and accurate answers based on the context.\n"
        f"Context:\n{context}\n"
        f"Q: {req.query}\n"
        "A:"
    )

    # 4. Generate answer
    generated = generate_answer(prompt)

    # 5. Stop at next Q: if present
    if "Q:" in generated:
        answer = generated.split("Q:")[0].strip()
    else:
        answer = generated

    # 6. Measure timing
    end = time.perf_counter()
    timing_ms = round((end - start) * 1000, 2)

    return {
        "answer": answer,
        "source_docs": source_list[0],
        "timing_ms": timing_ms
    }
