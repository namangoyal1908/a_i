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
prompt1 ="hlo "
prompt2="what do u know about ai ml "
prompt3="what is the difference between ai and ml "

#***********************************************************************************************************
prompts = [prompt1, prompt2, prompt3]

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages, max_tokens=1000)
    usage = response.usage
    print(f"Prompt: {prompt}-->usage tokens :{usage.prompt_tokens}, completion tokens :{usage.completion_tokens}, total tokens :{usage.total_tokens}finish_reason:{response.choices[0].finish_reason}")