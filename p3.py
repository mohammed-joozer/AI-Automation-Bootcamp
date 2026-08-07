import asyncio
import time

async def fetch_lead(lead_id):
    print(f"Fetching lead {lead_id}...")
    await asyncio.sleep(2)  # Fake API delay
    print(f"Lead {lead_id} received!")

async def main():
    start_time = time.time()
    
    # 3 API calls ko ek sath trigger kar rahe hain
    await asyncio.gather(
        fetch_lead(1),
        fetch_lead(2),
        fetch_lead(3)
    )
    
    print(f"Total Time Taken: {round(time.time() - start_time, 2)} seconds")

asyncio.run(main())