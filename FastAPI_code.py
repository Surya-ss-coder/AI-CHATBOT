from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from Chatbot import get_response

app = FastAPI(title="Smart Chatbot API")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@app.get("/")
def health_check():
    return {"status": "ok", "message": "Chatbot API is running"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    reply = get_response(request.message)
    return ChatResponse(reply=reply)