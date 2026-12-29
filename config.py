from pathlib import Path
from dotenv import dotenv_values, load_dotenv
import os

BASE_DIR = Path(__file__).parent

# Keys never go in this code: the repo is public. They come from Streamlit secrets
# (on Streamlit Cloud) or from a file named env or .env, next to this file or in
# Desktop/Research.
_dirs = [BASE_DIR, Path.home() / "Desktop" / "Research"]
_dirs += [d / "Desktop" / "Research" for d in sorted(Path.home().glob("OneDrive*"))]
ENV_FILES = [d / n for d in _dirs for n in (".env", "env", "env.txt", ".env.txt")]
for _f in ENV_FILES:
    if _f.is_file():
        load_dotenv(_f)


def grok_settings() -> tuple[str, str, str]:
    """Key, URL and deployment, read fresh each time so changes need no restart."""
    import streamlit as st

    found: dict = {}
    for f in reversed(ENV_FILES):  # the first file in the list wins
        if f.is_file():
            found.update({k: v for k, v in dotenv_values(f).items() if v})
    try:
        secrets = st.secrets.to_dict()
    except Exception:  # no secrets file, or it is not valid
        secrets = {}
    names = ("GROK_API_KEY", "GROK_BASE_URL", "GROK_DEPLOYMENT")
    return tuple(str(secrets.get(n) or found.get(n) or os.getenv(n) or "").strip() for n in names)


# Only used by the old ingest.py / embedder.py, not by the bot
CHROMA_DIR      = BASE_DIR / "chroma_db"
COLLECTION_NAME = "intcom_systems"
GEMINI_API_KEY  = os.getenv("GEMINI_API_KEY", "")
