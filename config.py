from pathlib import Path
from dotenv import load_dotenv
import os

# Load API keys from TPF project .env
TPF_ENV = Path(r"C:\Users\SG0705302\Desktop\TPF\coforge.codeinsightai-re\.env")
load_dotenv(TPF_ENV)

BASE_DIR        = Path(__file__).parent
CHROMA_DIR      = BASE_DIR / "chroma_db"
PORT            = 8530

GEMINI_MODEL       = "gemini-3.5-flash-lite"
GEMINI_EMBED_MODEL = "models/gemini-embedding-001"
COLLECTION_NAME    = "intcom_systems"

GEMINI_API_KEY    = os.getenv("GEMINI_API_KEY") or "AQ.Ab8RN6K2LVyeRJhun6RyIfQpedHqlZ1sQ2G77TzJdGIkoa4QnQ"
os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY  # embedder.py reads it from the environment
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

SAMPLE_QUESTIONS = [
    "What does Intcom Systems do?",
    "What cloud and Azure solutions does Intcom offer?",
    "Who are Intcom's technology partners?",
    "What cybersecurity services does Intcom provide?",
    "Which industries does Intcom serve?",
    "What is Microsoft 365 Copilot and how does Intcom deploy it?",
    "What Adobe solutions does Intcom offer?",
    "What is the DPDP Act and how does Intcom help with compliance?",
    "How many years of experience does Intcom have?",
    "How can I contact Intcom Systems?",
    "What modern workplace solutions does Intcom provide?",
    "What is Intcom's track record and success rate?",
    "Where is Intcom Systems located?",
    "What is Intcom's approach to Zero Trust security?",
    "What open roles does Intcom currently have?",
]
