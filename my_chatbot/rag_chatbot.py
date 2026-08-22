from groq import Groq
from pypdf import PdfReader
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# PDF padhna
def load_resume(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# Resume load karo
resume_text = load_resume("Ashutosh_Sharma_Resume-3.pdf")
print("✅ Resume load ho gaya!")

# Chat with resume context
messages = []

system_prompt = f"""Tum ek helpful assistant ho jo sirf resume ke basis pe sawaalon ke jawab deta hai.

Yeh resume hai:
{resume_text}

Sirf resume ki information se jawab do. Agar koi cheez resume mein nahi hai toh bolo 
"Yeh information resume mein nahi hai."
"""

print("=== Resume RAG Chatbot ===")
print("Apne resume ke bare mein kuch bhi poochho!")
print("'quit' likho band karne ke liye\n")

while True:
    user_input = input("Aap: ").strip()
    
    if user_input.lower() == "quit":
        print("Alvida!")
        break
    
    if not user_input:
        continue
    
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            *messages
        ]
    )
    
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    
    print(f"aashu's AI: {reply}\n")