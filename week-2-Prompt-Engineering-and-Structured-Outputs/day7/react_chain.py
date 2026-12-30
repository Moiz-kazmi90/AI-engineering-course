import os
import ast
import json
import operator

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("API key kaha hai bhai")

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-20b"
MAX_STEPS = 8


# Tool 1: Product price (sample values, rupees mein)
def get_product_price(product):
    prices = {"iphone 17": 1000, "iphone 15": 500}
    price = prices.get(product.strip().lower())

    if price is None:
        return f"Product not found: {product}"

    return f"{price} rupees"


# Tool 2: Safe calculator
def calculator(expression):
    allowed = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }

    def calculate(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in allowed:
            return allowed[type(node.op)](calculate(node.left), calculate(node.right))

        raise ValueError("Invalid expression")

    try:
        return str(calculate(ast.parse(expression, mode="eval").body))
    except Exception:
        return "Calculator error! Use only numbers and + - * /"


FUNCTIONS = {
    "get_product_price": get_product_price,
    "calculator": calculator,
}


def make_tool(name, description, argument):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {argument: {"type": "string"}},
                "required": [argument],
            },
        },
    }


# Model ko tools ke baare mein yahan se pata chalta hai
TOOLS = [
    make_tool("get_product_price", "Get the price of a product in rupees", "product"),
    make_tool("calculator", "Solve a math expression, e.g. 100 - 20", "expression"),
]

SYSTEM_PROMPT = """
You are a shopping assistant.
Use get_product_price to get prices and calculator for all math.
Never invent prices. When you have everything, give a short final answer.
"""


def run_agent(question):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]

    for step in range(1, MAX_STEPS + 1):
        print(f"\n------------------\nSTEP {step}\n------------------")

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            temperature=0,
            reasoning_effort="low",
        )

        message = response.choices[0].message

        # Koi tool call nahi, matlab final answer
        if not message.tool_calls:
            print("Final Answer:", message.content)
            return message.content

        messages.append({
            "role": "assistant",
            "content": message.content or "",
            "tool_calls": [call.model_dump() for call in message.tool_calls],
        })

        for call in message.tool_calls:
            name = call.function.name

            try:
                args = json.loads(call.function.arguments)
                print(f"Action: {name}({args})")
                observation = FUNCTIONS[name](**args)
            except Exception as error:
                observation = f"Tool error: {error}"

            print("Observation:", observation)

            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": observation,
            })

    print("Stopped: maximum steps reached.")
    return None


if __name__ == "__main__":
    run_agent("""
I have 5000 rupees.

What is the price of an iPhone 17?
How much money will I have left?
""")