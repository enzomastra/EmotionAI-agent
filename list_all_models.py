import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

with open('/app/models_list.txt', 'w') as f:
    for m in genai.list_models():
        f.write(f"Model: {m.name}\n")
        f.write(f"Display: {m.display_name}\n")
        f.write("-" * 30 + "\n")
print("Done writing models list.")
