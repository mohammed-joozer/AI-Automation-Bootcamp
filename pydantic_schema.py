from pydantic import BaseModel

class AIResponse(BaseModel):
    summary: str
    sentiment: str
    confidence_score: float
# Notice karo yeh ek JSON string hai (single quotes ke andar exact JSON structure)
mock_api_payload = '{"summary": "User wants to buy a high-end agent", "sentiment": "positive", "confidence_score": "0.95"}'
parsed_data = AIResponse.model_validate_json(mock_api_payload)
print(parsed_data.summary)

print(type(parsed_data.confidence_score))   