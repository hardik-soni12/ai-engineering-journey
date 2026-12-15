from pydantic import BaseModel, Field
from enum import Enum

class ThinkingLevel(str, Enum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'

class ChatREQ(BaseModel):
    thinking_level: ThinkingLevel = ThinkingLevel.LOW
    prompt: str = Field(min_length=1)


class ChatRES(BaseModel):
    response: str


class ChatHISTORY(BaseModel):
    id: int
    prompt: str
    response: str

