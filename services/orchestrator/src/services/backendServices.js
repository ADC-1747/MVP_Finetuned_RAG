import fetch from "node-fetch";

const BACKEND_URL = process.env.BACKEND_URL || "http://embedding_service:8000";

export async function handleChat(req, res) {
  try {
    const { user_id, query, k } = req.body;
    console.log(req.body);
    // Example: call FastAPI /llm/generate
    const response = await fetch(`${BACKEND_URL}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ user_id: user_id, query: query , k: k}),
    });
    const data = await response.json();

    res.json({
      answer: data.answer,
      source_docs: data.source_docs, // later integrate vector search
      timing_ms: data.timing_ms
    });
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: "Chat request failed" });
  }
}
