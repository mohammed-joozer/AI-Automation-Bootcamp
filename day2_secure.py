import os
from dotenv import load_dotenv

# .env file se variables load karo
load_dotenv()

# Operating system se key mango
api_key = os.getenv("OPENAI_API_KEY")

print("Key loaded successfully:", api_key)