from fastapi import APIRouter
from pydantic import BaseModel
from app.utils.ai_client import get_chat_client
from emergentintegrations.llm.chat import UserMessage
from reportlab.pdfgen import canvas
from io import BytesIO
from fastapi.responses import StreamingResponse

router = APIRouter()

class FileRequest(BaseModel):
    title: str
    content: str

@router.post("/generate/pdf")
async def generate_pdf(req: FileRequest):
    chat = get_chat_client()
    llm_resp = await chat.send_message(UserMessage(text=f"Rewrite for PDF titled '{req.title}': {req.content}"))
    pdf_buffer = BytesIO()
    c = canvas.Canvas(pdf_buffer)
    c.setFont("Helvetica", 12)
    textobject = c.beginText(40, 800)
    for line in llm_resp.splitlines():
        textobject.textLine(line)
    c.drawText(textobject)
    c.showPage()
    c.save()
    pdf_buffer.seek(0)
    return StreamingResponse(pdf_buffer, media_type="application/pdf", headers={"Content-Disposition":"attachment; filename=generated.pdf"})
