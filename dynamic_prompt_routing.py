import os
import json
from typing import Literal
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field

# 1. Environment Setup
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 2. Classification Schema
class IntentClassification(BaseModel):
    category: Literal["technical_support", "sales_lead", "billing_inquiry"]
    confidence_score: float = Field(description="Confidence from 0.0 to 1.0")
    reasoning: str

# 3. Step 1: AI Router (Classifier)
def classify_intent(user_query: str) -> IntentClassification:
    system_prompt = f"""
    Analyze the incoming user query and classify its intent into exactly one category.
    Return ONLY a JSON object matching this schema:
    {json.dumps(IntentClassification.model_json_schema())}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ],
        response_format={"type": "json_object"},
        temperature=0.0
    )

    return IntentClassification.model_validate_json(response.choices[0].message.content)

# 4. Step 2: Specialized Handlers
def handle_sales(query: str):
    print("\n [ROUTED TO: Sales Agent Persona]")
    prompt = "You are a top sales closer. Respond enthusiastically to pitch enterprise plans."
    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": prompt}, {"role": "user", "content": query}]
    )
    print(f"AI Response: {res.choices[0].message.content}")

def handle_tech_support(query: str):
    print("\n [ROUTED TO: Senior DevOps Engineer Persona]")
    prompt = "You are a concise technical engineer. Give direct troubleshooting steps."
    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": prompt}, {"role": "user", "content": query}]
    )
    print(f"AI Response: {res.choices[0].message.content}")

def handle_billing(query: str):
    print("\n [ROUTED TO: Finance & Billing Specialist Persona]")
    prompt = "You are a billing specialist. Explain invoice and payment policies politely."
    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "system", "content": prompt}, {"role": "user", "content": query}]
    )
    print(f"AI Response: {res.choices[0].message.content}")

# 5. Main Execution Flow
if __name__ == "__main__":
    sample_queries = [
        "Hi, our API keys are throwing 401 unauthorized errors in production!",
        "We are a team of 100 looking to buy 50 seats for your AI platform.",
        "Where can I download my tax invoice for last month's subscription?"
    ]

    for idx, query in enumerate(sample_queries, start=1):
        print(f"\n==================== Query #{idx} ====================")
        print(f"User Input: \"{query}\"")
        
        # Route
        classification = classify_intent(query)
        print(f"Category: {classification.category.upper()} (Confidence: {classification.confidence_score})")
        print(f"Reasoning: {classification.reasoning}")

        # Dispatch
        if classification.category == "technical_support":
            handle_tech_support(query)
        elif classification.category == "sales_lead":
            handle_sales(query)
        elif classification.category == "billing_inquiry":
            handle_billing(query)