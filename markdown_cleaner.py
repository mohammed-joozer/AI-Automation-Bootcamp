
from pydantic import BaseModel
import asyncio
import time

# 1. Schemas Define Karo
class LeadInput(BaseModel):
    name: str 
    email: str 
    budget: int 
    tech_stack: str

class LeadOutput(BaseModel):
    name: str 
    priority: str 
    assigned_rep: str

# 2. AI Agent Logic Function (Single Lead Output)
async def analyze_lead_with_ai(lead: LeadInput) -> LeadOutput:
    await asyncio.sleep(1)  # Simulating AI API delay
    
    # Simple IF-ELSE logic to evaluate budget
    if lead.budget >= 10000 and lead.tech_stack == "Python":
        priority_val = "HIGH"
        rep_val = "SAI Lead Specialistt"
    else:
        priority_val = "LOW"
        rep_val = "Junior Agent"
        
    # LeadOutput format me result return karo
    return LeadOutput(
        name=lead.name,
        priority=priority_val,
        assigned_rep=rep_val
    )

# 3. Execution Pipeline (Batch Processing)
async def main():
    start_time = time.time()
    
    # Raw Data List
    raw_leads = [
        {"name": "John Doe", "email": "john@ex.com", "budget": "15000", "tech_stack": "Python"},
        {"name": "Jane Smith", "email": "jane@ex.com", "budget": 3000, "tech_stack": "java"},
        {"name": "Alex Turner", "email": "alex@ex.com", "budget": "12000", "tech_stack": "c++"}
    ]
    
    # Step 1: Raw Dicts ko LeadInput Pydantic Objects me convert karo
    input_objects = [LeadInput(**data) for data in raw_leads]
    
    # Step 2: Teeno ko Parallel AI Processing ke liye bhejo
    results = await asyncio.gather(*(analyze_lead_with_ai(lead) for lead in input_objects))
    
    # Step 3: Structured Results Print Karo
    print("\n--- AI AGENT PROCESSING RESULTS ---")
    for res in results:
        print(f"Lead: {res.name} | Priority: {res.priority} | Assigned: {res.assigned_rep}")
        
    print(f"\nTotal Processing Time: {round(time.time() - start_time, 2)} seconds")

asyncio.run(main())