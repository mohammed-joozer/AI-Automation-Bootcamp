from pydantic import BaseModel
import asyncio
import time

class Lead(BaseModel):
    name: str
    email: str
    budget: int

async def process_lead(raw_data):
    lead = Lead(**raw_data)  # Dict unpacking + Pydantic validation
    await asyncio.sleep(1)   # Fake AI processing delay
    print(f"[DONE] {lead.name} - Budget: {lead.budget}")
    return lead

async def main():
    start_time = time.time()
    
    # 3 Raw Dictionaries (Notice lead 1 & 3 have budget as strings)
    leads_data = [
        {"name": "John Doe", "email": "john@ex.com", "budget": "15000"},
        {"name": "Jane Smith", "email": "jane@ex.com", "budget": 25000},
        {"name": "Alex Turner", "email": "alex@ex.com", "budget": "5000"}
    ]
    
    # Three leads are being processed in parallel
    #asyncio.gather() list accept nahi karta, usay values alag-alag (comma-separated) chahiye hotay hain—jaise gather(task1, task2, task3).
    # us packet ko khol (unpack) kar teeno tasks ko gather me direct pass kar deta hai. * ye unpack operator hai.
    await asyncio.gather(*(process_lead(data) for data in leads_data))
    
    print(f"Total Time Taken: {round(time.time() - start_time, 2)} seconds")#ye bataiga ke total kitne second lagega leads ko process karne ke liye

asyncio.run(main())