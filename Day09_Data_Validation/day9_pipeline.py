#Day 8 me JSON output se dict mila tha, lekin agar budget negative aaye ya email me @ missing ho, toh system crash ho sakta hai. Day 9 me hum Pydantic models ka use karke strict type checks aur validation apply karenge.
import os
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional

# Environment variables load karo
load_dotenv()

# ---------------------------------------------------------
# 1. PYDANTIC SCHEMA DEFINITION (Data Contracts)
# ---------------------------------------------------------
class LeadSchema(BaseModel):
    name: str = Field(..., description="Full name of the lead")
    email: Optional[str] = Field("unknown@noemail.com", description="Valid email address")
    company: str = Field("Unknown", description="Company or organization name")
    budget_usd: int = Field(0, description="Estimated budget in USD")
    urgency: str = Field("Medium", description="Urgency: Low, Medium, or High")
    summary: str = Field(..., description="Brief request summary")

    @field_validator('budget_usd')
    def validate_budget(cls, v):
        if v < 0:
            return 0  # Negative budget ko zero par reset karo
        return v

# ---------------------------------------------------------
# 2. OOP ENTERPRISE PIPELINE ENGINE
# ---------------------------------------------------------
class EnterpriseLeadPipeline:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY missing hai .env file me!")
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.3-70b-versatile"

    def extract_and_validate(self, email_text: str) -> Optional[LeadSchema]:
        system_prompt = f"""
        You are an Enterprise CRM Data Extraction Agent.
        Extract data from the lead email into a valid JSON matching this schema:
        - name: string
        - email: string
        - company: string
        - budget_usd: integer
        - urgency: Low | Medium | High
        - summary: string

        Output ONLY valid JSON. No markdown ticks, no extra text.
        """

        try:
            response = self.client.chat.completions.create(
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
            
            # Pydantic validation magic: dict ko LeadSchema object me convert karta hai
            validated_lead = LeadSchema(**parsed_dict)
            return validated_lead

        except Exception as e:
            print(f"❌ Pipeline Validation Error: {e}")
            return None

# ---------------------------------------------------------
# 3. RUNNER LOGIC
# ---------------------------------------------------------
if __name__ == "__main__":
    test_email = """
    Hi team, I am Sarah Jenkins from Apex Digital. We are looking for an AI solution 
    to automate our customer support. Our budget is around $8,500 and we need this done ASAP.
    Reach me at sarah@apexdigital.com.
    """

    pipeline = EnterpriseLeadPipeline()
    validated_data = pipeline.extract_and_validate(test_email)

    if validated_data:
        print("\n✅ Validated Lead Object (Pydantic Model):")
        print(f"Name: {validated_data.name}")
        print(f"Budget: ${validated_data.budget_usd}")
        print(f"Email: {validated_data.email}")
        print(f"Raw Dump: {validated_data.model_dump()}")