
from pydantic import BaseModel, ValidationError
import asyncio
import time

# 1. Pydantic Model (No trailing commas)
class AIanalysis(BaseModel):
    lead_name: str
    summary: str
    is_qualified: bool

# 2. Async AI Processor Function
async def process_lead_ai(name: str, raw_text: str) -> AIanalysis:
    await asyncio.sleep(1) # AI processing delay
    
    cleaned_string = raw_text.replace("```json", "").replace("```", "").strip()

    try:
        # JSON parsing
        return AIanalysis.model_validate_json(cleaned_string)
    except ValidationError:
        print(f"[ALERT] AI Output corrupted for {name}! Triggering Fallback...")
        # Crash safety default object
        return AIanalysis(
            lead_name=name,
            summary="Parsing Failed",
            is_qualified=False
        )

# 3. Master Execution Pipeline
async def main():
    start_time = time.time()
    
    # 3 Raw String Payloads (Lead 1: Valid, Lead 2: Broken, Lead 3: Valid Markdown)
    leads_data = [
        ("MJ", '{"lead_name": "MJ", "summary": "High intent enterprise buyer", "is_qualified": true}'),
        ("Unknown Lead", '```json\n{"summary": "User requested demo call"}\n```'),  # Corrupted (missing fields)
        ("Ali", '```json\n{"lead_name": "Ali", "summary": "Wants custom build", "is_qualified": true}\n```')
    ]
    
    # Batch Processing
    tasks = [process_lead_ai(name, text) for name, text in leads_data]
    results = await asyncio.gather(*tasks)
    
    print("\n--- FINAL AGENT BATCH RESULTS ---")
    for res in results:
        print(f"Lead: {res.lead_name} | Qualified: {res.is_qualified} | Summary: {res.summary}")
        
    print(f"\nTotal Processing Time: {round(time.time() - start_time, 2)} seconds")

asyncio.run(main())