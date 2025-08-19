import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_prompt(query, reviews):
    return f"""
You are a local vibe expert AI. Recommend places based on reviews.

User query: {query}

Reviews:
{reviews}

Generate vibe cards:
- Title (place name)
- Emojis for vibe
- Tags (like cozy, budget-friendly, etc.)
- Short description (1–2 lines)
"""

def generate_vibes(query, reviews):
    if not reviews:
        return "Sorry, no relevant reviews found."
    
    prompt = generate_prompt(query, reviews)
    model = genai.GenerativeModel("gemini-2.5-pro")
    response = model.generate_content(prompt)
    return response.text
