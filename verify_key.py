import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

try:
    print("Testing gemini-2.5-flash with current API key...")
    model = genai.GenerativeModel('models/gemini-2.5-flash')
    response = model.generate_content("Hello")
    print("\n--- KEY WORKS! ---")
    print(f"Response: {response.text}")
except Exception as e:
    print("\n--- KEY TEST FAILED ---")
    import traceback
    traceback.print_exc()
