from pydantic import BaseModel, Field

class ChatREQ(BaseModel):
    prompt: str = Field(min_length=1)


class ChatRES(BaseModel):
    response: str


class ChatHISTORY(BaseModel):
    id: int
    prompt: str
    response: str

