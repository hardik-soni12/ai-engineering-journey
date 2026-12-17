from fastapi import HTTPException, status, Depends
from .schemas import ChatRES, ChatREQ, ChatHISTORY
from ...core.database import tempDB
from ...core.context_manager import context_manager
from ...core.config import settings
from google import genai
from typing import List, Dict


id = 0

class AI_CHAT_Services:
    def __init__(self, db) -> None:
        self.db = db
        
    def chat(self, user_input: ChatREQ, client: genai.Client) -> ChatRES:
        if settings.CONTEXT_MANAGER:
            print(f'Context manager turned on!')
            user = context_manager(user_input=user_input.prompt)
            print('*'*10+'context'+'*'*10)
            print('\n',user)
        else:
            user = user_input.prompt
        response = client.interactions.create(
            model=settings.LLM_MODEL,
            system_instruction=settings.SYSTEM_INSTRUCTIONS,
            input=user,
            generation_config={
                'thinking_level': user_input.thinking_level,
                'max_output_tokens': settings.MAX_TOKEN_OUTPUT
            },
        )

        answer = response.output_text
        
        global id
        id+=1
        self.db[id] = {
            'user': user_input.prompt,
            'model_response': answer
        }

        return ChatRES(response=answer)


    def chat_history(self) -> List[ChatHISTORY]:
        return [
            {
                'id': chat_id,
                'prompt': data['user'],
                'response': data['model_response']
            }
            for chat_id, data in self.db.items()
        ]
