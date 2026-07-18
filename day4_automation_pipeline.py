import os
import requests
from dotenv import load_dotenv

# 1. Environment variables load karo
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY") 

def run_automation_pipeline():
    fetch_url = "https://jsonplaceholder.typicode.com/users"
    submit_url = "https://jsonplaceholder.typicode.com/posts"
    
    print("🤖 Automation Started: Fetching raw leads...")
    
    try:
        # STEP 1: Internet se saari raw leads (users) uthao
        response = requests.get(fetch_url)
        if response.status_code != 200:
            print("Failed to fetch leads.")
            return
            
        users = response.json()
        print(f"Successfully fetched {len(users)} raw leads. Processing filters...\n")
        
        # STEP 2: Loop chala kar ek ek user ko check karo
        for user in users:
            company_name = user["company"]["name"]
            
            # Agar company ke naam me 'Group' aata ho, toh hum use VIP Lead samjhenge
            if "Group" in company_name:
                print(f"🔥 VIP Lead Found: {user['name']} from '{company_name}'")
                
                # Payload tayar karo submit karne ke liye
                payload = {
                    "lead_name": user["name"],
                    "email": user["email"],
                    "company": company_name,
                    "processed_by": "MJ_AI_Agent"
                }
                
                # Secure Headers banaye
                headers = {
                    "Authorization": f"Bearer {API_KEY}",
                    "Content-Type": "application/json"
                }
                
                # STEP 3: Secure POST request bhejo (No nested try needed)
                response_post = requests.post(submit_url, json=payload, headers=headers)
                
                # Success Check (Hum return nahi karenge, sirf print karenge taaki loop agli lead par jaye)
                if response_post.status_code == 201:
                    print(f"✅ Sync Successful! Server Response ID: {response_post.json()['id']}\n")
                else:
                    print(f"❌ Sync Failed for {user['name']}. Status: {response_post.status_code}\n")
                    
        print("🏁 Automation Pipeline finished processing all filtered leads!")
                
    except Exception as e:
        print(f"Error running pipeline: {e}")

# Pipeline ko run karo
run_automation_pipeline()