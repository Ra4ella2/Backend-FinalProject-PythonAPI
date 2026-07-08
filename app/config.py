import os

from dotenv import load_dotenv

load_dotenv()

EIA_API_KEY = os.getenv("EIA_API_KEY")
EIA_BASE_URL = os.getenv("EIA_BASE_URL", "https://api.eia.gov/v2")

if not EIA_API_KEY:
    raise RuntimeError("EIA_API_KEY is missing. Add it to .env")