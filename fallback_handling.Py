from pydantic import BaseModel, ValidationError

class AIResponse(BaseModel):
    summary: str
    sentiment: str
    confidence_score: float

# Broken JSON Payload (Syntax error / incomplete structure)
broken_ai_payload = """```json
{
    "summary": "User requested demo call",
    "sentiment": "positive"
```""" # Notice: confidence_score missing hai aur syntax broken hai

def safe_clean_and_parse(raw_text: str) -> AIResponse:
    cleaned_string = raw_text.replace("```json", "").replace("```", "").strip()
    
    try:
        # Step 1: Parse karne ki koshish karo
        return AIResponse.model_validate_json(cleaned_string)
    except ValidationError:
        print("[ALERT] AI Output corrupted! Triggering Fallback Object...")
        # Step 2: Crash hone ke bajaye safety default object return karo
        return AIResponse(
            summary="Error: AI output could not be parsed",
            sentiment="unknown",
            confidence_score=0.0
        )

# Execution
result = safe_clean_and_parse(broken_ai_payload)

print("\n--- FINAL PIPELINE OUTPUT ---")
print("Summary:", result.summary)
print("Sentiment:", result.sentiment)
print("Score:", result.confidence_score)