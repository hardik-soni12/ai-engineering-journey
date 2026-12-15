from fastapi import APIRouter, status, HTTPException, Depends
from ...core.database import tempDB
from .schemas import ChatHISTORY, ChatRES, ChatREQ
from google import genai
from ...core.config import settings
from .services import AI_CHAT_Services
from typing import List, Dict

def client_setup():
    client = genai.Client(
        api_key=settings.GEMINI_API
    )
    return client


router = APIRouter(prefix='/ai')

@router.post('/chats', response_model=ChatRES, status_code=status.HTTP_201_CREATED)
def ai_chat(payload: ChatREQ, client: genai.Client = Depends(client_setup)) -> ChatRES:
    service = AI_CHAT_Services(tempDB)
    chat_res = service.chat(user_input=payload, client=client)
    if not chat_res:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='something went wrong!'
        )

    return chat_res


@router.get('/chats', response_model=List[ChatHISTORY], status_code=status.HTTP_200_OK)
def all_chats() -> List[ChatHISTORY]:
    service = AI_CHAT_Services(tempDB)
    chat_history = service.chat_history()
    return chat_history