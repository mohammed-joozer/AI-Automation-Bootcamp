import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# 1. Real Python Tools (Functions)
def calculate_discount(price: float, discount_percentage: float) -> str:
    final_price = price - (price * (discount_percentage / 100))
    return f"Original: ${price}, Discounted Price: ${final_price:.2f}"

def check_inventory(product_name: str) -> str:
    stock_db = {"laptop": 15, "phone": 0, "headphone": 42}
    count = stock_db.get(product_name.lower(), -1)
    if count == -1:
        return f"Product '{product_name}' not found."
    elif count == 0:
        return f"Product '{product_name}' is Out of Stock."
    return f"Product '{product_name}' has {count} units available."

# Map tool names to actual functions
AVAILABLE_TOOLS = {
    "calculate_discount": calculate_discount,
    "check_inventory": check_inventory
}

# 2. Define Tool Schemas for Groq API
tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate_discount",
            "description": "Calculates final price after applying discount percentage.",
            "parameters": {
                "type": "object",
                "properties": {
                    "price": {"type": "number", "description": "Original product price"},
                    "discount_percentage": {"type": "number", "description": "Discount percent like 10, 20"}
                },
                "required": ["price", "discount_percentage"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_inventory",
            "description": "Checks stock availability for a specific product name.",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {"type": "string", "description": "Name of product (e.g., laptop)"}
                },
                "required": ["product_name"]
            }
        }
    }
]

# 3. Process Query with Tool Calling
def process_user_query(user_query: str):
    print(f"\nUser Query: \"{user_query}\"")
    
    # First API Call
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": user_query}],
        tools=tools,
        tool_choice="auto"
    )

    response_message = response.choices[0].message
    tool_calls = response_message.tool_calls

    if tool_calls:
        print(f" AI decided to call {len(tool_calls)} Tool(s)!")
        
        for tool_call in tool_calls:
            func_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            
            print(f" Executing Tool: '{func_name}' with Arguments: {args}")
            
            # Execute python function dynamically
            function_to_call = AVAILABLE_TOOLS[func_name]
            result = function_to_call(**args)
            print(f" Tool Output: {result}")
    else:
        print(f" AI Response (Direct): {response_message.content}")

if __name__ == "__main__":
    process_user_query("Can you check if we have laptop in stock?")
    process_user_query("What will be the price of $1200 laptop after a 15% discount?")
    process_user_query("Tell me a funny joke about programming.")