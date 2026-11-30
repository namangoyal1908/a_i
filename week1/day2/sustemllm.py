import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables. Please set it in your .env file.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"
role="user"
prompt="hlo bitch "
message_system={
    "role": "system",
    "content": "You are my strict  seniour ."
}
message={
    "role": role,
    "content": prompt

}
messages=[message_system,message]
response = client.chat.completions.create(model=model, messages=messages,temperature=0.7)
#print(response)

print("$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")
answer = response.choices[0].message.content
print(answer)