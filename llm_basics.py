import os
from fastapi import FastAPI, Depends, HTTPException, status
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()

temp_db = {}

id = 0

app = FastAPI()

class ChatREQ(BaseModel):
    prompt: str

def clientsetup():
    client = genai.Client(
        api_key=os.getenv('GEMINI_API')
    )
    return client


@app.post('/chats', status_code=status.HTTP_201_CREATED)
def chat(user_input: ChatREQ, client: genai.Client = Depends(clientsetup)):
    user_inp = ''
    for i, d in temp_db.items():
        user_inp += str(d.get('user', '-')) + '\n' + str(d.get('bot', '-')) + '\n'
    user_inp += '\n' + user_input.prompt
    print(f'\n context: \n{user_inp}\n')
    
    response = client.interactions.create(
        model="gemini-2.5-flash",
        input=user_inp,
        generation_config={
            'thinking_level': 'low'
        },
    )
    global id
    id += 1
    temp_db[id] = {
        'user': user_input.prompt,
        'bot': response.output_text
    }

    return response.output_text


@app.get('/chats')
def all_chats():
    return temp_db