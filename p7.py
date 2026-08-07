from pydantic import BaseModel

# 1. Pydantic Model
class AIResponse(BaseModel):
    summary: str
    sentiment: str
    confidence_score: float

# 2. AI ka Markdown noise wala raw payload
raw_ai_payload = """```json
{
    "summary": "Client agreed to $20k enterprise plan",
    "sentiment": "positive",
    "confidence_score": "0.98"
}
```"""

# 3. Clean and Parse Function
def clean_and_parse_json(raw_text: str) -> AIResponse:
    # Step A: Noise saaf karke clean JSON string nikalo
    cleaned_string = raw_text.replace("```json", "").replace("```", "").strip()
    
    # Step B: Direct Pydantic se validate aur cast karo (No json.loads needed!)
    return AIResponse.model_validate_json(cleaned_string)

# 4. Output Execution
parsed_object = clean_and_parse_json(raw_ai_payload)

print("Summary:", parsed_object.summary)
print("Score Type:", type(parsed_object.confidence_score)) # Will show float
print("Full Object:", parsed_object)Inherited.