import os
import math
from dotenv import load_dotenv
from duckduckgo_search import DDGS
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def web_search(query: str) -> str:
    """Search the internet for current information, news, or facts.
    
    Args:
        query: The search query string
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
            if not results:
                return "No results found."
            output = ""
            for r in results:
                output += f"Title: {r['title']}\nSummary: {r['body']}\n\n"
            return output
    except Exception as e:
        return f"Search error: {str(e)}"


def calculator(expression: str) -> str:
    """Perform mathematical calculations using Python math expressions.
    
    Args:
        expression: A valid Python math expression like 2+2 or sqrt(144) or 15*8
    """
    try:
        allowed = {
            'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
            'sqrt': math.sqrt, 'pi': math.pi, 'e': math.e,
            'log': math.log, 'abs': abs, 'round': round, 'pow': pow
        }
        result = eval(expression, {"__builtins__": {}}, allowed)
        return str(result)
    except Exception as ex:
        return f"Calculator error: {str(ex)}"


def run_agent(question: str) -> dict:
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=question,
            config=types.GenerateContentConfig(
                tools=[web_search, calculator],
                automatic_function_calling=types.AutomaticFunctionCallingConfig(
                    disable=False
                )
            )
        )
        return {"answer": response.text, "success": True}
    except Exception as e:
        return {"answer": f"Agent error: {str(e)}", "success": False}