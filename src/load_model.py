from google import genai
from config import google_api_key

client = genai.Client(api_key=google_api_key)

def generate_response(prompt, model):
    response = client.models.generate_content(model=model, contents=prompt)
    return response.text