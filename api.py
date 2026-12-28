
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict

from chat import get_response


# ---------------- FASTAPI APP ----------------

app = FastAPI(
    title="ChaiDocs AI API",
    description="Backend API for ChaiDocs AI chatbot",
    version="1.0.0",
)


# ---------------- CORS CONFIGURATION ----------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)


# ---------------- REQUEST MODEL ----------------

class ChatRequest(BaseModel):
    message: str
    chat_history: List[Dict[str, str]] = []


# ---------------- HOME ROUTE ----------------

@app.get("/")
def home():
    return {
        "status": "online",
        "message": "ChaiDocs AI API is running!"
    }


# ---------------- CHAT ROUTE ----------------

@app.post("/chat")
def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:
        answer = get_response(
            request.message,
            chat_history=request.chat_history,
        )

        return {
            "success": True,
            "response": answer,
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Chatbot error: {type(exc).__name__}: {exc}",
        )
