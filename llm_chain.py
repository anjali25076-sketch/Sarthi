from groq import Groq   
import os
from dotenv import load_dotenv
from persona import get_persona, persona
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)
def get_response(user_input, mode, history):
    persona = get_persona(mode)
    messages = [{"role":"system", "content":persona}]
    messages.extend(history)
    messages.append({"role":"user", "content":user_input})
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )
        return response.choices[0].message.content
    except Exception as e:
        return "I am having trouble connecting right now. Please try again."
        
    
    
if __name__ == "__main__":
    history = []
    response = get_response("I am feeling lonely today", "Friend", history)
    print(response)    
    
    
