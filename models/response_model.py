from pydantic import BaseModel

class SentimentResponse(BaseModel):

    sentiment:str
    confidence:float
    emotion:str
    urgency:str
    explanation:str
    recommendation:str