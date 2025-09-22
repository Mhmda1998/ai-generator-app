from fastapi import FastAPI
from dotenv import load_dotenv
import os

from app.routes import chat, image, file

load_dotenv()

app = FastAPI(
    title="AI Generator",
    description=f"مولد الذكاء الاصطناعي الشامل. تم التطوير بواسطة {os.getenv('APP_CREATOR')} 📧 {os.getenv('APP_CONTACT')}",
    version="1.0.0"
)

app.include_router(chat.router, prefix="/chat", tags=["Chat"])
app.include_router(image.router, prefix="/image", tags=["Image"])
app.include_router(file.router, prefix="/file", tags=["File"])

@app.get("/")
def root():
    return {
        "app": "AI Generator",
        "creator": os.getenv("APP_CREATOR"),
        "contact": os.getenv("APP_CONTACT")
    }
