import os
import json
import asyncio
from typing import Literal
from dotenv import load_dotenv
from groq import AsyncGroq
from pydantic import BaseModel, Field

# 1. Environment Setup
load_dotenv()
client = AsyncGroq(api_key=os.getenv("GROQ_API_KEY"))

# 2. Pydantic Output Schema
class TicketAnalysis(BaseModel):
    ticket_id: int
    customer_name: str
    category: Literal["sales", "support"]
    summary: str
    recommended_action: str

# 3. Internal Business Tools
def calculate_enterprise_quote(team_size: int) -> str:
    discount = 20 if team_size >= 50 else 10
    total_price = team_size * 40 * (1 - discount / 100)
    return f"Custom Quote Generated: ${total_price:.2f}/mo (Includes {discount}% bulk discount)"

def run_system_diagnostics() -> str:
    return "Diagnostic Report: All US-East API endpoints healthy. Server load 24%."

# 4. Async Worker Function
async def process_incoming_ticket(ticket_id: int, ticket_text: str) -> TicketAnalysis:
    print(f"[START] Worker processing Ticket #{ticket_id}...")

    system_prompt = f"""
    You are an automated Ops Agent. Parse the ticket and return ONLY JSON matching this schema:
    {json.dumps(TicketAnalysis.model_json_schema())}
    """

    try:
        # Step A: Live LLM Extraction
        response = await client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Ticket ID {ticket_id}: {ticket_text}"}
            ],
            response_format={"type": "json_object"},
            temperature=0.1
        )

        raw_content = response.choices[0].message.content.strip()
        analysis = TicketAnalysis.model_validate_json(raw_content)

        # Step B: Dynamic Tool Execution based on LLM Category
        if analysis.category == "sales":
            tool_res = calculate_enterprise_quote(team_size=60)
            analysis.recommended_action += f" | [Tool Output: {tool_res}]"
        else:
            tool_res = run_system_diagnostics()
            analysis.recommended_action += f" | [Tool Output: {tool_res}]"

        print(f"[COMPLETE] Ticket #{ticket_id} processed!")
        return analysis

    except Exception as e:
        print(f"[ERROR] Ticket #{ticket_id} failed: {e}")
        return TicketAnalysis(
            ticket_id=ticket_id,
            customer_name="Unknown",
            category="support",
            summary="Parsing Error",
            recommended_action="Escalate to human team"
        )

# 5. Parallel Batch Execution
async def main():
    incoming_tickets = [
        "Hi, I'm David from Acme Corp. We need pricing for a 60-person team to start next week.",
        "Hello, this is Elena. Our dashboard is failing to load analytics data since morning!"
    ]

    tasks = [process_incoming_ticket(idx + 1, text) for idx, text in enumerate(incoming_tickets)]
    results = await asyncio.gather(*tasks)

    print("\n==================== CAPSTONE PIPELINE OUTPUT ====================")
    for res in results:
        print(f"\nTicket #{res.ticket_id} | Customer: {res.customer_name} | Route: {res.category.upper()}")
        print(f"Summary: {res.summary}")
        print(f"Action: {res.recommended_action}")

if __name__ == "__main__":
    asyncio.run(main())