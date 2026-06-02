from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

class BuyGoldRequest(BaseModel):
    name: str
    amount: float


@app.get("/")
def home():
    return {"message": "Gold AI API Running Successfully"}


@app.post("/chat")
def chat(request: ChatRequest):

    user_message = request.message.lower()

    if "gold" in user_message:
        return {
            "response": "Gold can be a useful investment for diversification."
        }

    return {
        "response": "Please ask a question related to gold investments."
    }


@app.post("/buy-gold")
def buy_gold(request: BuyGoldRequest):

    gold_price_per_gram = 9800

    grams_purchased = request.amount / gold_price_per_gram

    return {
        "status": "success",
        "message": "Gold purchase completed successfully",
        "customer": request.name,
        "amount_invested": request.amount,
        "gold_price_per_gram": gold_price_per_gram,
        "grams_purchased": round(grams_purchased, 4)
    }