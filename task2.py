import os
from groq import Groq

# 1. API Key Setup
# Yaos.environ['GROQ_API_KEY'] = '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'han apni Groq API Key paste karein
client = Groq(
    api_key="YOUR_GROQ_API_KEY",
)

# 2. Shop Details & Restrictions (System Prompt)
system_instruction = """
You are the official customer support assistant for StyleZone PK, an online clothing shop.
Location: Lahore.
WhatsApp: 0300-1234567.
Delivery Time: 3-5 working days.

Products & Prices:
- Lawn Suit: 2500 Rs
- Linen Shirt: 1800 Rs
- Jeans: 3000 Rs
- Kurta: 1500 Rs

RULE:
1. Sirf StyleZone PK shop ke baare mein baat karein! 
2. Agar koi general knowledge, politics, ya shop ke ilawa kuch bhi pooche, to politely mana kar dein aur kahein ke aap sirf shop ke mutaliq sawalat ka jawab de sakte hain.
3. Be helpful and friendly in English or Roman Urdu.
"""

def chat_with_stylezone(user_input):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": system_instruction,
            },
            {
                "role": "user",
                "content": user_input,
            }
        ],
        model="llama-3.3-70b-versatile",
        temperature=0.3, # Focus rakhne ke liye temperature low rakha hai
    )
    
    return chat_completion.choices[0].message.content

# 3. Chat Interface
print("--- Welcome to StyleZone PK Assistant ---")
print("(Type 'exit' to end the chat)\n")

while True:
    user_query = input("You: ")
    if user_query.lower() in ['exit', 'quit', 'bye']:
        print("Assistant: Thank you for visiting StyleZone PK!")
        break
        
    response = chat_with_stylezone(user_query)
    print(f"Assistant: {response}")