from fastapi import APIRouter
from pydantic import BaseModel
from app.utils.ai_client import get_chat_client
from emergentintegrations.llm.chat import UserMessage

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/")
async def chat_endpoint(req: ChatRequest):
    chat = get_chat_client(provider="openai", model="gpt-4o-mini", system_message="You are an assistant built by هووووكه YEMEN.")
    resp = await chat.send_message(UserMessage(text=req.message))
    return {"reply": resp}
