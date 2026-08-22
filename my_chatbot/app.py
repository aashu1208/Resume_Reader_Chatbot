from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
from pypdf import PdfReader
from dotenv import load_dotenv
import os
import io

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Global resume storage
resume_text = ""
chat_history = []

@app.get("/", response_class=HTMLResponse)
async def home():
    return open("index.html").read()

@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    global resume_text, chat_history
    
    # PDF padhna
    contents = await file.read()
    reader = PdfReader(io.BytesIO(contents))
    
    resume_text = ""
    for page in reader.pages:
        resume_text += page.extract_text()
    
    chat_history = []
    return {"message": "Resume upload ho gaya! Ab kuch bhi poochho."}

@app.post("/chat")
async def chat(data: dict):
    global resume_text, chat_history
    
    if not resume_text:
        return {"reply": "Pehle resume upload karo!"}
    
    user_message = data.get("message", "")
    
    system_prompt = f"""You are a helpful assistant that answers questions about the following resume.
    
Resume:
{resume_text}

Answer questions based only on the resume. If something is not in the resume, say so."""

    chat_history.append({"role": "user", "content": user_message})
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            *chat_history
        ]
    )
    
    reply = response.choices[0].message.content
    chat_history.append({"role": "assistant", "content": reply})
    
    return {"reply": reply}