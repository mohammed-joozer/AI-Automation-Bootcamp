#EmailAutomationPipeline is a class that will classify the email and generate a reply based on the email
import os
from dotenv import load_dotenv
from groq import Groq

class EmailAutomationPipeline:
    def __init__(self):
        """
        Constructor: Yeh system start hote hi background me 
        API connection setup kar deta hai.
        """
        load_dotenv()
        self.api_key = os.environ.get("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("ERROR: Groq API Key nahi mili!")
        
        # Groq client ko class ka hissa bana diya
        self.client = Groq(api_key=self.api_key)
        self.model = "llama-3.1-8b-instant"

    def classify_email(self, email_body):
        """Agent 1: Classifier"""
        system_prompt = """
        You are an expert AI Lead Classifier. Categorize the email into exactly ONE tag:
        [HOT_LEAD], [SUPPORT], or [SPAM]. Respond with ONLY the tag.
        """
        response = self.client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": email_body}
            ],
            model=self.model,
            temperature=0.0
        )
        return response.choices[0].message.content.strip()

    def extract_details(self, email_body):
        """Agent 2: Data Extractor"""
        system_prompt = """
        Extract key business info. Format strictly:
        Budget: [Amount or 'Not Mentioned']
        Requirement: [1 sentence summary]
        """
        response = self.client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": email_body}
            ],
            model=self.model,
            temperature=0.0
        )
        return response.choices[0].message.content.strip()

    def generate_reply(self, email_body, category):
        """Agent 3: Reply Generator"""
        if category == "[SPAM]":
            return "NO_REPLY_NEEDED"
            
        system_prompt = f"""
        Write a professional 3-sentence reply for category: {category}.
        - If [HOT_LEAD]: Ask to book a slot via 'calendly.com/agency-meeting'.
        - If [SUPPORT]: State Ticket #1002 is generated.
        Sign off as 'AI Automation Team'.
        """
        response = self.client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": email_body}
            ],
            model=self.model,
            temperature=0.3
        )
        return response.choices[0].message.content.strip()

    def run_pipeline(self, inbox):
        """Orchestrator: Jo pure system ko chalata hai"""
        session_log = "=== ENTERPRISE AI AGENT REPORT ===\n\n"
        
        for index, email in enumerate(inbox, 1):
            sender = email["sender"]
            body = email["body"]
            
            tag = self.classify_email(body)
            info = self.extract_details(body) if tag == "[HOT_LEAD]" else "N/A"
            reply = self.generate_reply(body, tag)
            
            session_log += f"Sender: {sender}\nTag: {tag}\nInfo:\n{info}\nReply:\n{reply}\n"
            session_log += "==================================\n"
            print(f"⚡ Processed: {sender} -> {tag}")
            
        with open("leads_report.txt", "w") as file:
            file.write(session_log)
        print("\n🎉 Success: 'leads_report.txt' updated via Object-Oriented Pipeline!")

# --- 🚀 Execution ---
if __name__ == "__main__":
    # Test Data
    my_inbox = [
        {"sender": "Ali (Builder)", "body": "Need AI Chatbot integration. Budget $3,500. Call tomorrow?"},
        {"sender": "Zainab (Client)", "body": "The scraper broke down this morning. Fix it!"}
    ]
    
    # Class ka ek instance (Object) banana
    bot_system = EmailAutomationPipeline()
    
    # Pure pipeline ko ek command se chala dena
    bot_system.run_pipeline(my_inbox)