import os
from dotenv import load_dotenv, find_dotenv
from google import genai

load_dotenv()

google_api_key = os.getenv("api_key")