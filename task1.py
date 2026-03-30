import os
from groq import Groq

# 1. API Key Setup
# Yahos.environ['GROQ_API_KEY'] = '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'an apni Groq API Key dalein
client = Groq(
    api_key="YOUR_GROQ_API_KEY",
)

# 2. Restaurant Information & Rules (System Prompt)
system_rules = """
You are the official chatbot for Karachi Darbar restaurant. 
Location: Karachi, Saddar Table.
Timings: 12pm - 12am.
Booking Contact: 021-1234567.

Menu:
- Biryani: 500 Rs
- Nihari: 400 Rs
- Karahi: 800 Rs
- Naan: 50 Rs

RULES:
1. ONLY talk about Karachi Darbar.
2. If someone asks about anything else (world news, coding, other restaurants, etc.), strictly say: 
"I can only help you with Karachi Darbar related queries!"
3. Be polite and professional.
"""

def chat_with_restaurant(user_input):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": system_rules,
            },
            {
                "role": "user",
                "content": user_input,
            }
        ],
        model="llama-3.3-70b-versatile", # Aap "mixtral-8x7b-32768" bhi use kar sakte hain
        temperature=0.2, # Low temperature rakha hai taake bot idhar udhar ki baatein na kare
    )
    
    return chat_completion.choices[0].message.content

# 3. Chat Loop
print("--- Karachi Darbar Assistant (Type 'exit' to quit) ---")
while True:
    user_query = input("\nYou: ")
    if user_query.lower() in ['exit', 'quit', 'bye']:
        break
        
    response = chat_with_restaurant(user_query)
    print(f"Assistant: {response}")