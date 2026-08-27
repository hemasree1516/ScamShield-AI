from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from model import analyze_message


# Create FastAPI application
app = FastAPI(
    title="ScamShield AI",
    description="AI-powered scam message detection system",
    version="1.0.0"
)


# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request format
class MessageRequest(BaseModel):
    message: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "ScamShield AI API is running"
    }


# Message analysis endpoint
@app.post("/analyze")
def analyze(request: MessageRequest):

    if not request.message.strip():
        return {
            "error": "Please enter a message."
        }

    result = analyze_message(request.message)

    return result