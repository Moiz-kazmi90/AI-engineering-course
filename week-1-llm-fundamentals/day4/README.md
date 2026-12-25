# Day 4 – Pydantic and Structured LLM Outputs

## Overview

This project explores Pydantic and its role in AI engineering. It focuses on defining data schemas, validating data, and working with structured responses from Large Language Models (LLMs) using Python and the Groq API.

## Learning Objectives

- Understand Pydantic and data validation.
- Learn how to use `BaseModel`.
- Define schemas using Python type hints.
- Validate input data automatically.
- Understand structured LLM outputs.
- Integrate Pydantic with LLM applications.
- Secure API keys using environment variables.

## 1. What is Pydantic?

Pydantic is a Python library used for data validation and parsing based on Python type hints.

It helps ensure that data follows a predefined structure.

### Why use Pydantic?

- Automatic data validation
- Type checking and conversion
- Structured data handling
- Clear validation errors
- JSON serialization
- Schema generation

## 2. What is a Data Schema?

A schema defines the expected structure and data types of information.

For example, a student schema may contain:

| Field | Data Type |
|-------|-----------|
| name | str |
| age | int |
| semester | int |
| skills | list[str] |

## 3. Understanding BaseModel

`BaseModel` is the foundation of Pydantic models. It allows developers to define fields and validate data.

```python
from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    semester: int

student = Student(
    name="Ali",
    age=20,
    semester=5
)

print(student)
```

### Output

```text
name='Ali' age=20 semester=5
```

## 4. Data Validation

Pydantic validates data when a model is created.

```python
student = Student(
    name="Ali",
    age="twenty",
    semester=5
)
```

This produces a `ValidationError` because `"twenty"` cannot be converted into an integer.

Pydantic can also perform compatible type conversions. For example, `"20"` may be converted to `20` by default.

## 5. Field Constraints

The `Field` function allows us to define additional validation rules.

```python
from pydantic import BaseModel, Field

class Student(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18, le=60)
    semester: int = Field(ge=1, le=8)
```

| Parameter | Purpose |
|-----------|---------|
| `ge` | Greater than or equal to |
| `le` | Less than or equal to |
| `gt` | Greater than |
| `lt` | Less than |
| `min_length` | Minimum length |
| `max_length` | Maximum length |
| `description` | Description of a field |

## 6. Pydantic Serialization

### Convert a model to a dictionary

```python
print(student.model_dump())
```

### Convert a model to JSON

```python
print(student.model_dump_json(indent=2))
```

### Generate a JSON schema

```python
print(Student.model_json_schema())
```

These methods are useful for APIs, structured outputs and application integration.

## 7. Structured LLM Outputs

Normally, an LLM generates natural language responses.

However, AI applications often require predictable data structures instead of free-form text.

### Unstructured Output

```text
Ali is a 20-year-old computer science student
who knows Python and Java.
```

### Structured Output

```json
{
    "name": "Ali",
    "age": 20,
    "field": "Computer Science",
    "skills": ["Python", "Java"]
}
```

Structured outputs make it easier to integrate LLM responses with backend services, databases and AI agents.

## 8. Defining an LLM Response Schema

```python
from pydantic import BaseModel, Field

class StudentResponse(BaseModel):
    name: str = Field(description="Name of the student")
    age: int = Field(description="Age of the student")
    skills: list[str] = Field(
        description="List of technical skills"
    )
```

This schema defines the expected structure of a student response.

## 9. Validating JSON Responses

```python
from pydantic import BaseModel

class StudentResponse(BaseModel):
    name: str
    age: int
    skills: list[str]

json_data = """
{
    "name": "Ali",
    "age": 20,
    "skills": ["Python", "Java"]
}
"""

student = StudentResponse.model_validate_json(json_data)

print(student.name)
print(student.age)
print(student.skills)
```

### Output

```text
Ali
20
['Python', 'Java']
```

`model_validate_json()` parses JSON and validates it against the defined schema.

## 10. Structured Output Pipeline

```text
User Prompt
     |
     v
Python Application
     |
     v
Groq API / LLM
     |
     v
JSON Response
     |
     v
Pydantic Validation
     |
     +-------------------+
     |                   |
   Valid               Invalid
     |                   |
     v                   v
Python Object      Validation Error
     |
     v
Application / Database
```

Pydantic validates the response after generation. It does not automatically guarantee that the LLM will generate valid JSON. Provider-supported structured output features can help enforce the schema during generation.

## 11. Technologies Used

- Python
- Pydantic
- Groq API
- Groq Python SDK
- Python Dotenv
- UV Package Manager

## 12. Project Setup

### Install Dependencies

```bash
uv add pydantic groq python-dotenv
```

### Create an Environment File

Create a `.env` file in the Day 4 directory.

```env
GROQ_API_KEY=your_actual_groq_api_key
```

### Configure `.gitignore`

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

Never commit your API keys to GitHub.

### Load the API Key

```python
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
```

### Run the Project

```bash
uv run python sys_pydantic.py
```

## 13. Project Structure

```text
week-1-llm-fundamentals/
└── day4/
    ├── .env
    ├── .gitignore
    ├── .venv/
    ├── sys_pydantic.py
    ├── pyproject.toml
    ├── uv.lock
    └── README.md
```

## 14. Troubleshooting

### Error: API key not found

```text
ValueError: API key not found
```

Possible causes:

- Missing `.env` file.
- Incorrect environment variable name.
- Incorrect `.env` file path.
- Missing `load_dotenv()` call.
- Empty API key.

### Solution

1. Create `.env` in the Day 4 directory.
2. Add `GROQ_API_KEY` with the actual API key.
3. Install `python-dotenv`.
4. Load the `.env` file before calling `os.getenv()`.

```bash
uv add python-dotenv
ls -la
```

## 15. Real-World Applications

Pydantic and structured outputs are useful in:

- AI agents
- RAG applications
- Resume parsing
- Document information extraction
- API request validation
- LLM-based classification
- Tool calling
- FastAPI backend development
- AI automation workflows

## 16. Key Takeaways

- Pydantic validates data using Python type hints.
- `BaseModel` defines structured data models.
- `Field` adds constraints and metadata.
- `model_dump()` converts a model into a dictionary.
- `model_dump_json()` serializes a model into JSON.
- `model_validate_json()` validates JSON against a schema.
- Structured outputs make LLM responses easier to integrate into software applications.
- Environment variables help protect API credentials.

## Future Experiments

- Nested Pydantic models
- Custom field validators
- Optional fields and default values
- LLM structured output generation
- Validation error handling
- Structured extraction from unstructured text
- Integration with LangChain and LangGraph.