# AI Shopping Agent – Tool Calling with Groq

A Python-based AI Shopping Agent that uses **LLM Native Tool Calling** to understand user requests, execute Python functions, perform calculations, and generate accurate responses.

Built using **uv** for modern Python project and dependency management, and Groq API with the GPT-OSS 20B model.

## Overview

The AI Shopping Agent understands shopping-related questions, retrieves product prices through custom Python tools, performs mathematical calculations, and returns a final answer.

### Example

**User Input:**
```text
I have 5000 rupees.

What is the price of an iPhone 17?
How much money will I have left?
```

**Expected Output:**
```text
iPhone 17 price: 1000 rupees
Your remaining balance: 4000 rupees
```

*Note: Product prices are sample values defined in the Python code.*

## Features

- LLM integration using Groq API.
- GPT-OSS 20B language model.
- Native function/tool calling.
- Custom Python tool execution.
- Product price lookup.
- Safe mathematical calculations using AST.
- JSON-based tool argument parsing.
- Conversation history management.
- Iterative agent execution.
- Error handling and maximum step limits.
- Dependency management using uv.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| uv | Python project and dependency management |
| Groq API | LLM inference |
| GPT-OSS 20B | Language model |
| Groq Python SDK | API integration |
| JSON | Structured tool arguments |
| AST | Safe expression parsing |
| Operator | Mathematical operations |
| python-dotenv | Environment variable management |

## Project Structure

```text
AI-Shopping-Agent/
│
├── .venv/
├── agent.py
├── pyproject.toml
├── uv.lock
├── .env
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10+
- uv package manager
- Groq API key
- Internet connection

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-shopping-agent-tool-calling.git
```

### 2. Navigate to the Project

```bash
cd ai-shopping-agent-tool-calling
```

### 3. Install Dependencies

Install all project dependencies using uv:

```bash
uv sync
```

This command creates the virtual environment if needed and installs dependencies defined in `pyproject.toml` and `uv.lock`.

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/keys

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 5. Run the Agent

```bash
uv run agent.py
```

## Available Tools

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

The calculator validates expressions and permits only supported numeric operations.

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
4. Define tool schemas using JSON.
5. Send the user question and available tools to the LLM.
6. Receive structured tool calls.
7. Parse arguments using `json.loads()`.
8. Execute the corresponding Python functions.
9. Send tool results back using the `tool` message role.
10. Repeat until the model generates its final response or the maximum step limit is reached.

## Native Tool Calling

Unlike basic prompt-based agents that extract actions using regular expressions, this project uses Groq's native tool-calling interface.

The LLM generates structured tool calls, and the Python application executes the requested functions.

This provides a more structured approach to connecting LLMs with external Python functionality.

## Configuration

```python
MODEL = "openai/gpt-oss-20b"
MAX_STEPS = 8
```

- `MODEL`: Specifies the language model.
- `MAX_STEPS`: Limits agent iterations.
- `temperature=0`: Encourages consistent responses.
- `reasoning_effort="low"`: Sets the reasoning effort for the supported model/API.

## Security Considerations

- API keys are stored in environment variables.
- The calculator avoids unrestricted `eval()`.
- AST validation restricts supported mathematical operations.
- Only registered Python functions can be executed through the tool registry.
- Maximum agent steps prevent unlimited execution.

Production applications should additionally implement input validation, numeric limits, divide-by-zero handling, and resource restrictions.


## Learning Outcomes

Through this project, I practiced:

- Building LLM-powered AI agents.
- Implementing native tool calling.
- Designing custom Python tools.
- Working with JSON schemas and structured arguments.
- Managing conversation history.
- Implementing iterative tool execution.
- Understanding the interaction between LLMs and external tools.
- Using AST for safer mathematical expression evaluation.
- Managing Python projects and dependencies using uv.

## Author

**Syed Muhammad Moiz Kazmi**

Aspiring Software Engineer | AI Engineer | DevOps & Cloud Enthusiast

GitHub: https://github.com/Moiz-kazmi90

---

*Part of my hands-on AI Engineering learning journey, focused on building practical LLM applications and intelligent agents.*