leads = [
    {"name": "John Doe", "email": "john.doe@example.com", "budget": 10000},
    {"name": "Jane Smith", "email": "jane.smith@example.com", "budget": 2000},
]

def check_lead():
    for l in leads:
        if l["budget"] >= 5000:
            print(l["name"],"is a high priority lead")
        else:
            print(l["name"],"is a low priority lead")
print(check_lead())