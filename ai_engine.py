import google.generativeai as genai
from config import GEMINI_API_KEY
from prompts import SYSTEM_PROMPT

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

def ask_ai(user_prompt):

    prompt = SYSTEM_PROMPT + "\n\nUser Request:\n" + user_prompt

    response = model.generate_content(prompt)

    return response.text