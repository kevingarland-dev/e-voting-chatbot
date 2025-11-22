import os
from dotenv import load_dotenv
from fastapi import FastAPI, Query, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from bot_logic import generate_reply

load_dotenv()

app = FastAPI(
    title="EaseVote Chatbot API",
    description="FREE chatbot API for voting platform - No OpenAI costs!",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend's origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="static")

class ChatRequest(BaseModel):
    user_input: str

class ChatResponse(BaseModel):
    reply: str

@app.get("/")
async def home(request: Request):
    llm_provider = os.getenv("LLM_PROVIDER", "ollama")
    ollama_model = os.getenv("OLLAMA_MODEL", "llama3.2-1b")
    
    return {
        "message": "EaseVote Chatbot API is running",
        "status": "active",
        "provider": llm_provider,
        "model": ollama_model if llm_provider == "ollama" else "N/A",
        "docs": "/docs",
        "test_ui": "/chat-ui"
    }

@app.get("/chat-ui", include_in_schema=False)
async def chat_ui(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """Send a message to the chatbot"""
    try:
        reply = generate_reply(request.user_input)
        return ChatResponse(reply=reply)
    except Exception as e:
        return ChatResponse(reply=f"Error: {str(e)}")

@app.get("/chat")
def chat_get(user_input: str = Query(..., description="User's message")):
    """Send a message to the chatbot (GET method for easy testing)"""
    try:
        reply = generate_reply(user_input)
        return {"reply": reply}
    except Exception as e:
        return {"reply": f"Error: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)