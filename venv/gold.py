from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Gold AI API Running Successfully"}