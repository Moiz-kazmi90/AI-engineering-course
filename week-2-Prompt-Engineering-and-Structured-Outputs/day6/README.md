# LLM-Based Customer Complaint Classification

## Project Overview

This project demonstrates how to use a Large Language Model (LLM) to automatically classify customer complaints into predefined categories using **Prompt Engineering** and the **Groq API**.

The application analyzes a customer's complaint and identifies the most relevant category based on the instructions provided in the prompt.

## Learning Objectives

- Understand the fundamentals of Prompt Engineering.
- Learn how to structure effective prompts.
- Understand Role, Task, Constraints, and Output Format.
- Implement Few-Shot Prompting using examples.
- Apply classification logic using an LLM.
- Integrate the Groq API with Python.
- Handle API keys securely using environment variables.

## Technologies Used

- **Python** – Programming language.
- **Groq API** – LLM inference API.
- **GPT-OSS-20B** – Language model.
- **python-dotenv** – Environment variable management.
- **Prompt Engineering** – Designing structured prompts for reliable outputs.

## Classification Categories

The application classifies customer complaints into four possible categories:

| Category | Description |
|---|---|
| BILLING | Payment issues, invoices, incorrect charges, and refunds. |
| TECHNICAL | Hardware failures, software errors, and device malfunctions. |
| RETURN | Product returns, replacements, and exchanges. |
| OTHER | Complaints unrelated to the three main categories. |

## Prompt Engineering Concepts Implemented

### 1. Role

Defines the identity and responsibility of the LLM.

Example:
"You are an intelligent customer support ticket classification assistant."

### 2. Task

Clearly explains what the model needs to accomplish.

Example:
"Analyze the customer's complaint and classify it into exactly ONE category."

### 3. Constraints

Defines the boundaries and rules the model must follow.

- Select only one category.
- Do not provide multiple categories.
- Do not assume missing information.
- Use OTHER for unrelated complaints.

### 4. Output Format

Controls the structure of the model's response.

The model must return exactly one word:

`BILLING`, `TECHNICAL`, `RETURN`, or `OTHER`.

### 5. Few-Shot Prompting

Provides examples of customer complaints and their expected classifications to guide the model's behaviour.

### 6. Fallback

If the complaint does not match any predefined category, the model returns `OTHER`.

## Project Structure

```text
customer-complaint-classification/
│
├── .env
├── .gitignore
├── main.py
└── README.md
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd customer-complaint-classification
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install groq python-dotenv
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from the [Groq Console](https://console.groq.com/).

**Important:** Never share your API key or upload your `.env` file to GitHub.

### Step 5: Run the Application

```bash
python main.py
```

## Implementation

The application follows these steps:

1. Loads environment variables using `python-dotenv`.
2. Retrieves the Groq API key.
3. Initializes the Groq client.
4. Defines the GPT-OSS-20B model.
5. Creates a structured classification prompt.
6. Sends the prompt to the LLM through the chat completion API.
7. Extracts and returns the model's classification.

## Example

**Customer Complaint:**

```text
My laptop motherboard is not working.
```

**Expected Output:**

```text
TECHNICAL
```

Another example:

**Customer Complaint:**

```text
I was charged twice for my laptop.
```

**Expected Output:**

```text
BILLING
```

## Key Takeaways

Through this project, I learned how to:

- Communicate with LLMs using API calls.
- Build structured and effective prompts.
- Control LLM responses through explicit instructions.
- Implement zero-shot and few-shot classification concepts.
- Use environment variables to protect API credentials.
- Build a basic AI-powered customer support classification system.

## Future Improvements

- Accept customer complaints dynamically through user input.
- Process multiple complaints in batches.
- Add JSON-based structured responses.
- Implement classification confidence and validation.
- Build a REST API using FastAPI.
- Integrate the classifier into a customer support application.

## Author

**Syed Muhammad Moiz Kazmi**

Aspiring Software Engineer | AI Engineer | DevOps & Cloud Enthusiast

- GitHub: [Moiz-kazmi90](https://github.com/Moiz-kazmi90)

---

*This project is part of my personal AI Engineering learning journey, focusing on LLM fundamentals and practical Prompt Engineering implementations.*