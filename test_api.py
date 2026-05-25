from groq import Groq   
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)
response =  client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[ 
              {"role":"system", "content":"You are Sarthi, a friendly AI companion"},
              {"role":"user", "content":"Hello, tell me about yourself"}
    ]
)
print(response.choices[0].message.content)