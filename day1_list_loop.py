leads = [
    {"name": "Ahmed", "email": "ahmed@test.com", "status": "active"},
    {"name": "Bilal", "email": "bilal@test.com", "status": "inactive"},
    {"name": "Zain", "email": "zain@test.com", "status": "active"},
    {"name": "Omar", "email": "omar@test.com", "status": "pending"}
]
active_emails = []
def extract_active_emails():
    for l in leads:
        if l["status"] == "active": 
            active_emails.append({l['name']}, Email: {l['email']})
    return active_emails
obj=extract_active_emails()
print(obj)     