import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-20b"

def llm_ans(prompt):
    message={
        "role":"user",
        "content":prompt
    }
    messages=[message]
    respone=client.chat.completions.create(model=model , messages=messages)
    ans = respone.choices[0].message.content
    return ans


good_prompt = """
# ROLE
You are an intelligent customer support ticket classification
assistant for a company that sells mobile phones and laptops.

# TASK
Analyze the customer's complaint and classify it into
exactly ONE of the following categories:

1. BILLING: Issues related to payments, invoices, charges,
   refunds, or incorrect billing.

2. TECHNICAL: Issues related to hardware failures, software
   errors, device malfunctions, connectivity, or performance.

3. RETURN: Issues related to returning a purchased product,
   requesting a product replacement, or exchanging an item.

# CLASSIFICATION RULES
- Carefully understand the customer's complaint before classifying.
- Select only the category that best matches the main issue.
- Do not provide multiple categories.
- Do not assume information that the customer has not provided.
- If the complaint does not belong to any of the three
  categories, classify it as OTHER.

# OUTPUT FORMAT
- Return exactly ONE word.
- The word must be BILLING, TECHNICAL, RETURN, or OTHER.
- Do not include explanations, punctuation, or additional text.

# EXAMPLES

Complaint: "I was charged twice for my laptop."
Output: BILLING

Complaint: "My laptop motherboard is not working."
Output: TECHNICAL

Complaint: "I want to return my phone and get a refund."
Output: RETURN

Complaint: "I want to know your store location."
Output: OTHER

# CUSTOMER COMPLAINT
My laptop motherboard is not working.
"""


print(llm_ans(good_prompt))    
