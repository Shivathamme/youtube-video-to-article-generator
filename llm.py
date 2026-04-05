import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# ── Load .env file so GOOGLE_API_KEY is available ─────────────────────────────
load_dotenv()

# ── Create Gemini LLM ─────────────────────────────────────────────────────────
llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    google_api_key=os.environ.get('GOOGLE_API_KEY')
)
