import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Groq client initialize kiya
client = Groq(api_key=api_key)

def ask_free_ai(prompt_text):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # <-- Is comma ke missing hone se error tha!
            messages=[
                {
                    "role": "system", 
                    "content": "You are a strict, no-nonsense AI assistant. Do not write intros, do not write explanations, and do not guess or analyze names. Give EXACTLY what is asked in 1 clean line."
                },
                {
                    "role": "user", 
                    "content": prompt_text
                }
            ],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ Error: {e}"

# Test input
user_prompt = "Give me a 1-line motivational quote for Mohammed Joozer."
reply = ask_free_ai(user_prompt)

print("\n🤖 Free AI Reply:")
print(reply)