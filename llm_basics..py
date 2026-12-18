from google import genai
import os
from dotenv import load_dotenv
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv('GEMINI_API')
)

response = client.interactions.create(
    model=os.getenv('LLM_MODEL'),
    input='What is the square root of 49'
)

print(json.dumps(response.to_dict(), indent=2))