# 🚀 Day 1 — Python Environment & First LLM Integration

## 🎯 Learning Objectives

- Set up Python development environment using `uv`.
- Understand virtual environments.
- Manage Python dependencies.
- Configure environment variables.
- Integrate Groq API with Python.
- Generate the first response from an LLM.

## 🛠️ Technologies Used

- Python 3.12
- uv
- Groq API
- python-dotenv
- VS Code
- Ubuntu Linux

## 1. Project Setup

Create a Python project:

```bash
uv init day1
cd day1
```

Create virtual environment:

```bash
uv venv
```

Activate virtual environment:

```bash
source .venv/bin/activate
```

## 2. Install Dependencies

```bash
uv add groq python-dotenv
```

## 3. Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
```

Load environment variables:

```python
import os
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
```

## 4. First LLM Integration

Connect Python with Groq:

```python
from groq import Groq

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"

messages = [
    {
        "role": "user",
        "content": "Do you know Virat Kohli?"
    }
]

response = client.chat.completions.create(
    model=model,
    messages=messages
)

answer = response.choices[0].message.content

print(answer)
```

## 5. Key Concepts Learned

| Concept | Description |
|---|---|
| LLM | Large Language Model |
| API | Application Programming Interface |
| Groq | LLM inference platform |
| API Key | Authentication credential |
| dotenv | Loads environment variables |
| Chat Completions | Generates AI responses |
| Virtual Environment | Isolated Python environment |

## 6. Practical Learning

- Created first Python AI project.
- Installed dependencies using `uv`.
- Configured Groq API.
- Sent prompts to an LLM.
- Retrieved AI-generated responses.
- Debugged Python tuple vs string errors.
- Understood API model errors.

## 📂 Project Structure

```text
day1/
├── .venv/
├── .env
├── hello_llm.py
└── pyproject.toml
```

## ✅ Day 1 Checklist

- [x] Python environment setup
- [x] uv installation and usage
- [x] Virtual environment
- [x] Package installation
- [x] Environment variables
- [x] Groq API integration
- [x] First LLM response

## 🎯 Outcome

Successfully created my first Python application connected to a Large Language Model using Groq API.

**Next:** System Role, User Role, Temperature and Prompt Engineering.

---

*AI Engineering Journey | Week 1 | Day 1*