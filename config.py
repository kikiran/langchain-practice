import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
RAILRADAR_API_KEY = os.getenv("RAILRADAR_API_KEY")

RAILRADAR_API_URL = "https://api.railradar.in"

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is not set in the environment variables.")

if not RAILRADAR_API_KEY:
    raise ValueError("RAILRADAR_API_KEY is not set in the environment variables.")
