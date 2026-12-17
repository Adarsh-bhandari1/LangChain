import os
from dotenv import load_dotenv
from openai import OpenAI
from langchain_groq import ChatGroq
load_dotenv()
groq_api_key = os.environ.get("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")
llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0,
    max_tokens=None,
    reasoning_format="parsed",
    timeout=None,
    max_retries=2,
    api_key = groq_api_key
)
response = llm.invoke("What is the capital of France?")
print(response.content)