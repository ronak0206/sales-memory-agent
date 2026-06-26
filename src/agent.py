import os
import ssl
import certifi
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

# Initialize clients
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

hindsight = Hindsight(
    base_url="https://api.hindsight.vectorize.io/v1",
    api_key=os.getenv("HINDSIGHT_API_KEY")
)
BANK_ID = os.getenv("HINDSIGHT_PIPELINE_ID")

def save_objection(prospect_name, objection):
    """Save objection to Hindsight memory - persists forever"""
    try:
        hindsight.retain(
            bank_id=BANK_ID,
            content=f"Prospect: {prospect_name} | Objection: {objection}",
            metadata={"prospect": prospect_name, "type": "objection"}
        )
        print(f"✅ Saved to Hindsight: [{prospect_name}] {objection}")
    except Exception as e:
        print(f"⚠️  Hindsight save error: {e}")

def recall_objections(prospect_name):
    """Recall objections from Hindsight memory"""
    try:
        results = hindsight.recall(
            bank_id=BANK_ID,
            query=f"What objections did {prospect_name} raise?"
        )
        return results
    except Exception as e:
        print(f"⚠️  Hindsight recall error: {e}")
        return None

def draft_followup(prospect_name, objections_text):
    """Draft a personalized follow-up email"""
    response = groq_client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert sales assistant. Write personalized follow-up emails that directly address past objections."
            },
            {
                "role": "user",
                "content": f"Write a follow-up email for {prospect_name} who had these objections:\n{objections_text}"
            }
        ]
    )
    return response.choices[0].message.content

def main():
    print("🤖 Sales Memory Agent Starting...")
    print("=" * 50)

    # --- SESSION 1: Save objections to Hindsight ---
    print("\n📞 Call 1 with John Smith...")
    save_objection("John Smith", "Price is too high, budget is tight this quarter")
    save_objection("John Smith", "Need to check with manager before deciding")

    print("\n📞 Call 2 with Sarah Johnson...")
    save_objection("Sarah Johnson", "Not sure if it integrates with existing tools")
    save_objection("Sarah Johnson", "Timeline is too aggressive for our team")

    # --- SESSION 2: Recall from Hindsight ---
    print("\n🧠 Recalling from Hindsight memory...")
    john_memory = recall_objections("John Smith")
    sarah_memory = recall_objections("Sarah Johnson")
    print(f"\n📋 John's recalled memory: {john_memory}")
    print(f"\n📋 Sarah's recalled memory: {sarah_memory}")

    # --- Draft personalized follow-ups ---
    print("\n✍️  Drafting follow-up for John Smith...")
    print("-" * 50)
    print(draft_followup("John Smith", "Price is too high\nNeeds manager approval"))

    print("\n✍️  Drafting follow-up for Sarah Johnson...")
    print("-" * 50)
    print(draft_followup("Sarah Johnson", "Integration concerns\nTimeline too aggressive"))

    print("\n✅ Done! All objections saved to Hindsight memory bank.")
    print("🧠 Restart the agent — it will still remember everything!")

if __name__ == "__main__":
    main()