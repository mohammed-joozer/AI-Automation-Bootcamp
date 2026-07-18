import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. Environment variables load karo
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# 2. OpenAI ka client initialize karo
client = OpenAI(api_key=api_key)

def ask_ai_agent(prompt_text):
    print(f"🧠 Sending prompt to AI: '{prompt_text}'")
    
    try:
        # 3. OpenAI Chat Completion API call (GPT-4o ya GPT-3.5-turbo)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo", # Ya gpt-4o jo bhi aap use karna chahein
            messages=[
                {"role": "system", "content": "You are a witty, expert AI Automation assistant named MJ-Agent."},
                {"role": "user", "content": prompt_text}
            ],
            temperature=0.7 # Creativity control (0.0 means precise, 1.0 means creative)
        )
        
        # 4. Response me se text data nikalna
        ai_reply = response.choices[0].message.content
        return ai_reply

    except Exception as e:
        # Agar fake key hai toh yahan Authentication Error (401) aayega, jo ke bilkul normal hai!
        return f"❌ OpenAI Error: {e}"

# --- TEST THE AI ---
user_prompt = "Give me a 1-line motivational quote for an automation engineer."
reply = ask_ai_agent(user_prompt)

print("\n🤖 AI Reply:")
print(reply)    