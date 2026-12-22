import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"
role = "user"
prompt =  "Start my Python technical interview."

# system message
message_system={
    "role":"system",
    "content":"""
           You are a senior software engineer conducting a technical interview.
           Ask one question at a time.
           Do not reveal the answer immediately.
           Evaluate the candidate's response and provide feedback.
            """
}
message = {
    "role": role,
    "content": prompt
}

messages = [message_system , message]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=1
)

answer = response.choices[0].message.content

print(answer)