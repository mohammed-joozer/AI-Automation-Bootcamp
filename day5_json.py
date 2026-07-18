# Day 5: Nested JSON Parsing Challenge Resolved

webhook_payload = {
    "event": "form_submission",
    "meta": {
        "browser": "Chrome",
        "location": {"country": "Pakistan", "city": "Karachi"}
    },
    "form_data": {
        "answers": [
            {"field_id": "q_1", "type": "text", "label": "Name", "value": "Mohammed Joozer"},
            {"field_id": "q_2", "type": "email", "label": "Email", "value": "mohammedjoozer.ai@gmail.com"},
            {"field_id": "q_3", "type": "number", "label": "Budget", "value": 5000}
        ]
    }
}

def get_client_city(data):
    # Direct dot/bracket notation se target tak pahuche aur use return kiya
    return data["meta"]["location"]["city"]

def get_client_email(data):
    # 1. Pehle hum us specific list tak pahuche jisme saare answers hain
    answers_list = data["form_data"]["answers"]
    
    # 2. Ab is list ke andar ek ek dictionary (item) par loop chalaya
    for item in answers_list:
        # 3. Agar us item ka label 'Email' hai, toh uski value return kar do
        if item["label"] == "Email":
            return item["value"]
            
    return "Email not found"


# --- TESTING YOUR CODE ---
city = get_client_city(webhook_payload)
email = get_client_email(webhook_payload)

print("--- Extraction Results ---")
print(f"Extracted City: {city}")
print(f"Extracted Email: {email}")