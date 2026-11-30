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
###########################################################################################################################################
from pydantic import BaseModel
class ticket(BaseModel):
    name:str
    email:str
    issue:str

schema=ticket.model_json_schema()

response_format={
    "type":"json_object"
}

system_prompt=f'''
extract the personal information from the ticket strictly based on this schema and give a json output.
{schema}'''

message_system={
    "role": "system",
    "content": system_prompt
}
text ="Hi, my name is Naman and I live in Delhi. You can reach me at naman.delhi24@gmail.com. I'm writing to complain about my recent order (#ORD-88421)—I received a damaged Bluetooth speaker instead of the wireless headphones I ordered. Please arrange a pickup and send a replacement or issue a full refund as soon as possible."
prompt=f'''
this is a custmer ticket . plz extract the personal information from this .
{text}'''
message={
    "role": role,
    "content": prompt

}
messages=[message_system, message]
response = client.chat.completions.create(model=model, messages=messages,response_format=response_format)
print(response)

print("$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")
answer = response.choices[0].message.content
print(answer)

import json
raw_json=answer
data_file=json.loads(raw_json)
ticket=ticket(**data_file)

print (ticket.name)
print(ticket.email)
print(ticket.issue)