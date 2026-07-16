import requests

def get_users_data():
    try:
        # Step 1: URL set kiya
        url = "https://jsonplaceholder.typicode.com/users"
        
        # Step 2: API hit ki aur data nikala
        response = requests.get(url)
        data = response.json() # Ab 'data' variable me 10 users ki List aa chuki hai
        
        # Step 3: Nayi khali list banayi
        final_users = []
        
        # Step 4: YAHAN APNA LOOP LAGAO
        # data variable par for loop chalao
        # Har user ka Name aur Email nikal kar final_users me append karo
        for d in data:
            final_users.append({"name": d["name"], "email": d["email"]}) 
        return final_users

    except Exception as e: # Ye general Exception hai jo har error pakar legi
        print("Bhai, network ya URL ka masla hai.")
        return []

# Function call karke print kar rahe hain
print(get_users_data())