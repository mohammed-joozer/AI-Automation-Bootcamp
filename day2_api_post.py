import requests

def send_lead_to_crm(name, email):
    # URL ko humne function ke andar rakha taaki scope clear rahe
    url = "https://jsonplaceholder.typicode.com/users"
    
    # 1. Payload: Parameter variables use kiye (bina quotes ke)
    payload = {
        "name": name, 
        "email": email,
        "status": "active"
    }

    # 2. Headers: Batane ke liye ke hum JSON bhej rahe hain
    headers = {
        "Content-Type": "application/json"
    }k

    try:
        # 3. Request: Ab ye function ke andar hai, toh isay 'payload' nazar aa raha hai
        response = requests.post(url, json=payload, headers=headers)
        
        # 4. Success Check: JSONPlaceholder user create hone par 201 status code deta hai
        if response.status_code == 201:
            print("Status Code:", response.status_code)
            print("Response Data:", response.json())
            return "Lead created successfully!"
        else:
            return f"Failed to create lead. Status code: {response.status_code}"
            
    except Exception as e:
        # Agar internet down ho ya server offline ho
        return f"Bhai, network ya URL ka masla hai: {e}"

# --- FUNCTION CALLING ---
# Ab hum function ko call karenge aur output check karenge
result = send_lead_to_crm("Mohammed Joozer", "mohammedjoozer.ai@gmail.com")
print(result)