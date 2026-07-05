import json
import re
from prompts.sentiment_prompt import SYSTEM_PROMPT
from services.grok_client import analyze
from utils.validator import validate

def analyze_sentiment(text):
    validate(text)
    response = analyze(text, SYSTEM_PROMPT)
    
    # Clean response in case there's Markdown or extra text
    json_match = re.search(r'\{.*\}', response, re.DOTALL)
    if json_match:
        response = json_match.group(0)
    
    return json.loads(response)