import asyncio
import os
import sys

# Add app to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.therapeutic_agent import TherapeuticAgent
import google.generativeai as genai

async def test():
    agent = TherapeuticAgent()
    
    emotion_data = {
        "emotion_summary": {
            "sad": 64,
            "angry": 38,
            "surprise": 20,
            "fear": 33,
            "neutral": 28,
            "happy": 2
        },
        "timeline": {
            "0": "sad",
            "1": "sad",
            "109": "angry",
            "113": "angry",
            "114": "angry",
            "115": "angry",
            "116": "fear"
        }
    }
    
    user_message = "Basado en los datos de esta sesión, identifícame en qué momento exacto ocurrió el quiebre emocional más fuerte."
    
    try:
        print("Calling generate_recommendations...")
        result = await agent.generate_recommendations(
            patient_id="1",
            therapist_id="therapist_id",
            emotion_data=emotion_data,
            user_message=user_message
        )
        print("Success!")
        print(result)
    except Exception as e:
        print("\n--- ERROR CAUGHT ---")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test())
