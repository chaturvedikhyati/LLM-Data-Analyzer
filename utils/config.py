import os
from dotenv import load_dotenv

load_dotenv()

AIPIPE_TOKEN = os.getenv("AIPIPE_TOKEN")
AIPIPE_OPENAI_BASE = os.getenv("AIPIPE_OPENAI_BASE")

if not AIPIPE_TOKEN:
    raise ValueError("AIPIPE_TOKEN missing")

if not AIPIPE_OPENAI_BASE:
    raise ValueError("AIPIPE_OPENAI_BASE missing")
