from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).parent

# Keys live in a file named env or .env, never in this code: the repo is public.
# Looked for next to this file first, then in Desktop/Research.
_dirs = [BASE_DIR, Path.home() / "Desktop" / "Research"]
_dirs += [d / "Desktop" / "Research" for d in sorted(Path.home().glob("OneDrive*"))]
for _d in _dirs:
    for _name in (".env", "env", "env.txt", ".env.txt"):
        if (_d / _name).is_file():
            load_dotenv(_d / _name)

GROK_API_KEY    = os.getenv("GROK_API_KEY", "").strip()
GROK_BASE_URL   = os.getenv("GROK_BASE_URL", "").strip()
GROK_DEPLOYMENT = os.getenv("GROK_DEPLOYMENT", "").strip()

# Only used by ingest.py / embedder.py (the older Gemini search index)
CHROMA_DIR      = BASE_DIR / "chroma_db"
COLLECTION_NAME = "intcom_systems"
GEMINI_API_KEY  = os.getenv("GEMINI_API_KEY", "")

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
