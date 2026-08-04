#Production systems me emails ek-ek karke sequential process karna slow hota hai (agar 10 emails hain aur har request me 2 seconds lagte hain, toh 20 seconds lagenge). Day 10 me hum Async Processing seekhenge taaki 10 emails ek sath parallelly process ho sakein (~2 seconds total time).
#Day 10 me hum Async Processing seekhenge taaki 10 emails ek sath parallelly process ho sakein (~2 seconds total time).
import os
import json
import asyncio
import time
from dotenv import load_dotenv
from groq import AsyncGroq
from pydantic import BaseModel, Field
from typing import Optional, List

load_dotenv()

# ---------------------------------------------------------
# 1. PYDANTIC SCHEMA
# ---------------------------------------------------------
class LeadSchema(BaseModel):
    name: str = Field(..., description="Full name of the lead")
    company: str = Field("Unknown", description="Company name")
    budget_usd: int = Field(0, description="Estimated budget in USD")
    summary: str = Field(..., description="Brief summary")

# ---------------------------------------------------------
# 2. ASYNC ENTERPRISE PIPELINE ENGINE
# ---------------------------------------------------------
class AsyncLeadPipeline:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY missing!")
        # Non-blocking Async Client
        self.client = AsyncGroq(api_key=api_key)
        self.model = "llama-3.3-70b-versatile"

    async def extract_lead_async(self, email_id: int, email_text: str) -> Optional[LeadSchema]:
        """Ek single email ko asynchronously process karta hai."""
        system_prompt = """
        Extract lead details into valid JSON:
        - name: string
        - company: string
        - budget_usd: integer
        - summary: string
        """

        try:
            print(f"⏳ [Email #{email_id}] Processing started...")
            
            # await keyword se execution block nahi hota, dusre tasks chalta rehta hai
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": email_text}
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )

            raw_json = response.choices[0].message.content
            parsed_dict = json.loads(raw_json)
            validated_lead = LeadSchema(**parsed_dict)
            
            print(f"✅ [Email #{email_id}] Extracted: {validated_lead.name} (${validated_lead.budget_usd})")
            return validated_lead

        except Exception as e:
            print(f"❌ [Email #{email_id}] Error: {e}")
            return None

    async def process_batch(self, emails: List[str]):
        """Saari emails ko parallel (concurrently) execute karta hai."""
        tasks = [self.extract_lead_async(i + 1, email) for i, email in enumerate(emails)]
        
        # asyncio.gather saare async tasks ko ek sath run karta hai
        results = await asyncio.gather(*tasks)
        return results

# ---------------------------------------------------------
# 3. RUNNER LOGIC
# ---------------------------------------------------------
async def main():
    sample_emails = [
        "Hi, I am Mark from TechCorp. Looking for AI solution with $12,000 budget.",
        "Hey, Elena here from DesignStudio. Need automation setup around $4,500.",
        "Hello! David from CloudSystems, budget is $25,000 for enterprise pipeline."
    ]

    pipeline = AsyncLeadPipeline()

    start_time = time.time()
    print("🚀 Starting Batch Async Processing...\n")
    
    results = await pipeline.process_batch(sample_emails)
    
    end_time = time.time()
    total_time = round(end_time - start_time, 2)

    valid_leads = [r for r in results if r is not None]
    print(f"\n🎉 Processed {len(valid_leads)}/{len(sample_emails)} leads successfully in {total_time} seconds!")

if __name__ == "__main__":
    # Event loop run karne ke liye asyncio.run
    asyncio.run(main())