import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv
from agent import run_agent

load_dotenv()

app = FastAPI(title="LangChain AI Agent")

app.mount("/static", StaticFiles(directory="frontend"), name="static")

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return FileResponse("frontend/index.html")

@app.post("/ask")
async def ask(request: QuestionRequest):
    result = run_agent(request.question)
    return result