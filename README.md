# LangChain AI Agent

An intelligent AI agent that thinks, searches the web, and performs calculations to answer questions — built with FastAPI, Gemini, and Google GenAI SDK.

## Tech Stack
- **Backend:** FastAPI, Python
- **AI Agent:** Google Gemini 2.5 Flash with automatic function calling
- **Tools:** DuckDuckGo Web Search, Python Calculator
- **Frontend:** HTML, CSS, JavaScript

## How It Works
1. User asks a question
2. Gemini decides which tool to use (web search, calculator, or general knowledge)
3. Tool executes and returns result
4. Gemini generates final answer using tool output

## Setup

```bash
git clone https://github.com/AnjaliSreenadh/langchain-agent
cd langchain-agent
python -m venv env
env\Scripts\activate
pip install -r requirements.txt
```

Create `.env` file:
GEMINI_API_KEY=your_gemini_api_key_here
Run:
```bash
uvicorn main:app --reload
```

Visit `http://127.0.0.1:8000`

## Example Questions
- "What is the latest news about artificial intelligence?"
- "What is 15% of 8500?"
- "Who is the CEO of Google and what is 2 to the power of 10?"
