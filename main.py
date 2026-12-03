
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
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserMessage(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "CPX AI is running"}

@app.post("/chat")
def chat(data: UserMessage):
    user_message = data.message.lower()

    if "hello" in user_message:
        reply = "Hello! I am CPX. How can I help you?"

    elif "who created you" in user_message:
        reply = "I was developed by Chatrubhuja Patra."

    elif "how are you" in user_message:
        reply = "I am doing great! What about you?"

    else:
        reply = "I am CPX. Let me think about that."

    return {"reply": reply}
