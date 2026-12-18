import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from pathlib import Path

load_dotenv() 

client = genai.Client(
    api_key=os.getenv('GEMINI_API')
)

# 1. problem = unstructured output
'''response = client.interactions.create(
    model=os.getenv('LLM_MODEL'),
    system_instruction='You are a helpful assistant',
    input='Give the Age, Name, and City of a fictional character.',
    generation_config={
        'max_output_tokens': os.getenv('MAX_TOKENS_OUTPUT')
    }
)

res = response.output_text
print(res)
print(type(res))'''


# 2. Naive fix - Ask for json in the prompt
'''response = client.interactions.create(
    model=os.getenv('LLM_MODEL'),
    system_instruction='You are a helpful assistant,  Respond in json format',
    input='Give the Age, Name, and City of a fictional character.',
    generation_config={
        'max_output_tokens': os.getenv('MAX_TOKENS_OUTPUT')
    }
)

res = response.output_text
print(res)
print(type(res)) ''' #still returns a str output coz wraps the result in ```json```, not reliable in production



# Best Approach: Using Pydantic

class Person(BaseModel):
    Name: str
    age: int
    city: str


response = client.interactions.create(
    model=os.getenv('LLM_MODEL'),
    system_instruction='You are a helpful assistant',
    input='Give the Age, Name, and City of a fictional character',
    generation_config={
        'temperature':2.0,
    },
    response_format={
        'type': 'text',
        'mime_type': 'application/json',
        'schema': Person.model_json_schema(),
    
    }
)

res = Person.model_validate_json(
    response.output_text
)

print(res)
print(type(res))
