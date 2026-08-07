import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load secret keys from .env file
load_dotenv()

# 2. Initialize Groq Client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 3. Live LLM Call
print("Sending request to Groq Live AI...")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "You are a witty AI sales assistant."},
        {"role": "user", "content": "Analyze this lead: 'Hi, we are an enterprise team with $50k budget looking for AI automation.' Keep it under 20 words."}
    ]
)

# 4. Print Response
print("\n--- LIVE AI RESPONSE ---")
print(response.choices[0].message.content)