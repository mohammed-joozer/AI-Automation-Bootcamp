import os
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field

# 1. Load Secrets
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 2. Desired Output Schema
class LeadEvaluation(BaseModel):
    lead_name: str
    company_size: int
    intent_score: int = Field(description="Score from 1 to 10")
    recommended_action: str

# 3. Dynamic Prompt with Schema Instruction
raw_lead_text = "Hey, I am Sarah from Acme Corp (250 employees). We urgently need an AI bot to automate support tickets."

system_prompt = f"""
You are an expert Lead Qualifier. 
Evaluate the user lead and return ONLY a valid JSON object matching this schema:
{json.dumps(LeadEvaluation.model_json_schema())}

DO NOT include markdown code blocks (like ```json), commentary, or intro text. Return raw JSON string only.
"""

print("Evaluating lead with Live AI...")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": raw_lead_text}
    ],
    temperature=0.1 # Low randomness for strict structured output
)

raw_output = response.choices[0].message.content.strip()

# 4. Parse directly into Pydantic
try:
    evaluated_lead = LeadEvaluation.model_validate_json(raw_output)
    print("\n--- SUCCESSFULLY QUALIFIED LEAD ---")
    print(f"Name: {evaluated_lead.lead_name}")
    print(f"Company Size: {evaluated_lead.company_size}")
    print(f"Intent Score: {evaluated_lead.intent_score}/10")
    print(f"Action: {evaluated_lead.recommended_action}")
except Exception as e:
    print(f"[ERROR] Parsing failed: {e}")
    print(f"Raw Output was: {raw_output}")