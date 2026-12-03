
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="CPX AI Backend")

client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY")
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "CPX AI Backend is running!"}

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        response = client.responses.create(
            model="gpt-6",
            instructions=(
                "You are CPX, a helpful AI voice assistant "
                "developed by Chatrubhuja Patra. "
                "Give clear, friendly and concise answers."
            ),
            input=request.message
        )

        return {"reply": response.output_text}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Sorry, CPX encountered an error."
        )
