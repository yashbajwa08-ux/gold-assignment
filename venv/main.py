from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "Gold AI API Running Successfully"}

@app.post("/chat")
def chat(request: ChatRequest):
    user_message = request.message.lower()

    if "gold" in user_message:
        return {
            "response": "Gold can be a useful investment for diversification. You can also buy digital gold through Simplify Money. Would you like to proceed?"
        }

    return {
        "response": "Please ask a question related to gold investments."
    }