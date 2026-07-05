from openai import OpenAI
from config import GROK_API_KEY, MODEL_NAME

client = OpenAI(
    api_key=GROK_API_KEY,
    base_url="https://api.x.ai/v1"
)

def analyze(user_prompt, sys_prompt):
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": sys_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        raise Exception(f"Grok API Error: {str(e)}")