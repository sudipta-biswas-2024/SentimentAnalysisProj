from fastapi import FastAPI, HTTPException
from services.sentiment_service import analyze_sentiment
from pydantic import BaseModel

class SentimentRequest(BaseModel):
    text: str

app = FastAPI()

@app.post("/sentiment")
def sentiment(data: SentimentRequest):
    try:
        return analyze_sentiment(data.text)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))