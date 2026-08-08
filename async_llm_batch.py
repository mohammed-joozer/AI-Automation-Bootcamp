import os
import asyncio
import time
import json
from dotenv import load_dotenv
from groq import AsyncGroq
from pydantic import BaseModel

# 1. Load Keys & Initialize Async Client
load_dotenv()
client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))

# 2. Schema
class QuickLeadSummary(BaseModel):
    client_name: str
    is_urgent: bool
    summary: str

# 3. Async AI Function with Strict JSON Mode & Fallback
async def analyze_lead_async(lead_id: int, lead_text: str):
    print(f"[START] Processing Lead #{lead_id}...")
    
    system_prompt = f"""
    You are a data extractor. Return ONLY a valid JSON object matching this schema:
    {json.dumps(QuickLeadSummary.model_json_schema())}
    """

    try:
        response = await client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": lead_text}
            ],
            response_format={"type": "json_object"},  # Force JSON at API level
            temperature=0.0
        )
        
        raw_content = response.choices[0].message.content.strip()
        summary_obj = QuickLeadSummary.model_validate_json(raw_content)
        
        print(f"[COMPLETE] Lead #{lead_id} done!")
        return summary_obj

    except Exception as e:
        print(f"[ERROR] Lead #{lead_id} failed: {e}")
        return QuickLeadSummary(
            client_name="Unknown", 
            is_urgent=False, 
            summary="Failed to parse lead data"
        )

# 4. Main Parallel Execution
async def main():
    leads = [
        "I am John from TechCorp. We need emergency fix for our AI workflow today!",
        "Hi, I am Mark. Just browsing your pricing page for next quarter.",
        "Sara here from FinTech. Looking to integrate automated email agents ASAP."
    ]

    start_time = time.time()
    
    tasks = [analyze_lead_async(idx + 1, lead) for idx, lead in enumerate(leads)]
    results = await asyncio.gather(*tasks)

    end_time = time.time()

    print("\n--- BATCH RESULTS ---")
    for res in results:
        print(f"Client: {res.client_name} | Urgent: {res.is_urgent} | Summary: {res.summary}")

    print(f"\nTotal Processing Time: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())