# AI Shopping Agent – Tool Calling with Groq

A Python-based AI Shopping Agent that uses **LLM Tool Calling** to understand user requests, execute Python functions, perform calculations, and generate accurate responses.

This project demonstrates how to build an AI agent using Groq API and native function/tool calling instead of manually parsing LLM responses with regular expressions.

## Overview

The AI Shopping Agent can understand shopping-related questions, retrieve product prices through custom Python tools, perform mathematical calculations, and return a final answer.

For example:

**User Input:**
```text
I have 5000 rupees.

What is the price of an iPhone 17?
How much money will I have left?
```

**Agent Execution:**
1. Understands the user's request.
2. Calls `get_product_price` to retrieve the product price.
3. Receives the tool result.
4. Calls `calculator` to calculate the remaining balance.
5. Generates the final response.

**Expected Output:**
```text
iPhone 17 price: 1000 rupees
Your remaining balance: 4000 rupees
```

*Note: Product prices are sample values defined in the Python code.*

## Features

- **LLM Integration:** Uses Groq API with the GPT-OSS 20B model.
- **Native Tool Calling:** Uses the model's structured function-calling capabilities.
- **Custom Python Tools:** Integrates Python functions into the AI agent.
- **Product Price Lookup:** Retrieves product prices using a predefined dictionary.
- **Safe Calculator:** Uses Python's `ast` module instead of unrestricted `eval()`.
- **JSON Argument Parsing:** Extracts structured arguments from tool calls.
- **Conversation Management:** Maintains message history throughout agent execution.
- **Tool Execution Loop:** Allows the model to call multiple tools when required.
- **Error Handling:** Handles invalid tool arguments and execution errors.
- **Maximum Step Limit:** Prevents unlimited agent execution.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM inference |
| GPT-OSS 20B | Language model |
| Groq Python SDK | API communication |
| JSON | Tool argument parsing |
| AST | Safe mathematical expression parsing |
| Operator | Mathematical operations |
| python-dotenv | Environment variable management |

## Project Structure

```text
AI-Shopping-Agent/
│
├── agent.py
├── .env
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10+
- Groq API Key
- Internet connection
- Basic understanding of Python

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Shopping-Agent.git
```

### 2. Navigate to the Project

```bash
cd AI-Shopping-Agent
```

### 3. Create a Virtual Environment

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install groq python-dotenv
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/keys

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 6. Run the Agent

```bash
python agent.py
```

## Available Tools

The agent currently has two custom tools.

### 1. get_product_price(product)

Retrieves the price of a product from a predefined Python dictionary.

Example:

```python
get_product_price("iphone 17")
```

Output:

```text
1000 rupees
```

Currently supported products:

| Product | Sample Price |
|---|---:|
| iPhone 17 | 1000 PKR |
| iPhone 15 | 500 PKR |

These are demonstration values, not actual market prices.

### 2. calculator(expression)

Performs mathematical calculations using Python's AST module.

Example:

```python
calculator("5000 - 1000")
```

Output:

```text
4000
```

Supported operations:

- Addition (+)
- Subtraction (-)
- Multiplication (*)
- Division (/)

The calculator validates the expression and only permits supported numeric operations.

## How the Agent Works

This project follows a tool-calling agent architecture.

```text
             User Question
                   |
                   v
             Groq LLM
                   |
                   v
          Understand the Request
                   |
                   v
             Select a Tool
                   |
           +-------+-------+
           |               |
           v               v
     Product Price      Calculator
           |               |
           v               v
       Python Tool      Python Tool
           |               |
           +-------+-------+
                   |
                   v
             Tool Results
                   |
                   v
            Back to the LLM
                   |
                   v
             Final Answer
```

### Execution Workflow

1. Initialize the Groq client using the API key.
2. Define custom Python functions.
3. Register functions in the `FUNCTIONS` dictionary.
4. Describe tools using JSON schemas.
5. Send the user question and available tools to the LLM.
6. Receive structured tool calls from the model.
7. Parse tool arguments using `json.loads()`.
8. Execute the corresponding Python functions.
9. Send tool results back using the `tool` message role.
10. Repeat until the model generates its final response or the maximum step limit is reached.

## Understanding Native Tool Calling

Unlike basic prompt-based agents that extract actions using regular expressions, this project uses Groq's native tool-calling interface.

Example tool definition:

```python
{
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "Solve a math expression",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string"
                }
            },
            "required": ["expression"]
        }
    }
}
```

The model can generate a structured tool call, which the Python application executes.

This makes tool integration more structured and reliable than parsing free-form text.

## Configuration

The agent uses the following configuration:

```python
MODEL = "openai/gpt-oss-20b"
MAX_STEPS = 8
```

- `MODEL`: Specifies the LLM used by the agent.
- `MAX_STEPS`: Limits the number of agent iterations.
- `temperature=0`: Encourages consistent responses.
- `reasoning_effort="low"`: Configures the reasoning effort for the supported model/API.

## Security Considerations

This project includes several basic security improvements:

- API keys are stored in environment variables.
- The calculator avoids unrestricted `eval()`.
- AST validation restricts supported mathematical operations.
- Tool execution is limited to registered Python functions.
- Agent iterations have a maximum step limit.

**Production considerations:** Further validation is still necessary. For example, add numeric input limits, divide-by-zero handling, tool argument schema validation, and restrictions on resource-intensive calculations.


## Learning Outcomes

Through this project, I practiced:

- Understanding LLM-powered AI agents.
- Implementing native function/tool calling.
- Designing custom Python tools.
- Working with JSON schemas and structured arguments.
- Managing agent conversation history.
- Implementing iterative tool execution.
- Understanding the difference between LLM reasoning and external tool execution.
- Building safer Python execution logic.

## Author

**Syed Muhammad Moiz Kazmi**

Aspiring Software Engineer | AI Engineer | DevOps & Cloud Enthusiast

- GitHub: https://github.com/Moiz-kazmi90

---

*This project is part of my hands-on AI Engineering learning journey, focused on building practical LLM applications and intelligent agents.*