# Day 8: Structured Outputs
import os
import json
from dotenv import load_dotenv
from groq import Groq

class LeadProcessorPipeline:
    """
    Enterprise AI Agent Pipeline to extract structured JSON data
    and apply dynamic business routing logic for incoming leads.
    """
    
    def __init__(self, model_name="llama-3.3-70b-versatile"):
        # Environment setup and client initialization
        load_dotenv()
        api_key = os.environ.get("GROQ_API_KEY")
        if not api_key:
            raise ValueError("❌ Error: GROQ_API_KEY is missing from environment variables.")
            
        self.client = Groq(api_key=api_key)
        self.model_name = model_name

    def extract_structured_json(self, email_body: str) -> dict:
        """
        Calls LLM with strict response_format to guarantee valid JSON output.
        """
        system_prompt = """
        You are a Lead Data Extraction AI. Extract structured data from the email into JSON.
        
        JSON Schema:
        {
            "client_name": "String",
            "company": "String or null",
            "budget_usd": Integer (or null if not mentioned),
            "services": ["list of strings"],
            "is_urgent": Boolean
        }
        
        Respond ONLY with valid JSON.
        """
        
        response = self.client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": email_body}
            ],
            model=self.model_name,
            temperature=0.0,
            response_format={"type": "json_object"}
        )
        
        # Safe Parsing from Raw String to Python Dictionary
        raw_content = response.choices[0].message.content.strip()
        return json.loads(raw_content)

    def route_and_enrich_lead(self, lead_data: dict) -> dict:
        """
        Applies business logic to prioritize leads based on budget.
        """
        budget = lead_data.get("budget_usd") or 0
        
        if budget >= 3000:
            lead_data["priority"] = "🔥 HIGH PRIORITY (VIP)"
            lead_data["assigned_to"] = "Senior Agency Partner"
        else:
            lead_data["priority"] = "🟢 STANDARD PRIORITY"
            lead_data["assigned_to"] = "Junior Automation Consultant"
            
        return lead_data

    def run_pipeline(self, emails: list, output_filename="crm_database.json"):
        """
        Processes a list of emails, enriches them, and saves to JSON database.
        """
        crm_records = []
        
        for idx, email in enumerate(emails, 1):
            print(f"Processing Email #{idx}...")
            
            # 1. Extraction
            extracted_json = self.extract_structured_json(email)
            
            # 2. Routing Logic
            enriched_record = self.route_and_enrich_lead(extracted_json)
            
            crm_records.append(enriched_record)
            print(f" Client: {enriched_record.get('client_name')} | Priority: {enriched_record['priority']}")

        # 3. Save to File Storage
        with open(output_filename, "w") as f:
            json.dump(crm_records, f, indent=4)
            
        print(f"\n✅ Pipeline Complete! Output saved to '{output_filename}'")


# --- Execution Block ---
if __name__ == "__main__":
    print("\n--- 🤖 ENTERPRISE OOP JSON PIPELINE ---")
    
    # Initialize Class
    pipeline = LeadProcessorPipeline()
    
    # Input Dataset
    test_emails = [
        "Hi, I am Sarah from BioHealth. We want an urgent AI web scraper. Budget is $8500.",
        "Hey! Need a simple Python script to clean Excel sheets. I can pay $500 max."
    ]
    
    # Run Complete Automation Pipeline
    pipeline.run_pipeline(test_emails)