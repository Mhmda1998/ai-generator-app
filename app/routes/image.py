from fastapi import APIRouter
from pydantic import BaseModel
from app.utils.ai_client import get_chat_client
from emergentintegrations.llm.chat import UserMessage

router = APIRouter()

class ImageRequest(BaseModel):
    prompt: str
    size: str = "1024x1024"

@router.post("/generate")
async def generate_image(req: ImageRequest):
    chat = get_chat_client(provider="openai", model="gpt-4o-mini")
    response = await chat.send_message(UserMessage(text=f"generate_image:{req.prompt}|size:{req.size}"))
    return {"image_result": response}
