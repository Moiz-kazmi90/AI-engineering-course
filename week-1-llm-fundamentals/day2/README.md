# 🤖 Day 2 — System Role, User Role & Temperature

## 🎯 Learning Objectives

- Understand System Role and User Role.
- Learn how system instructions control LLM behaviour.
- Understand Temperature.
- Experiment with different temperature values.
- Practice prompt engineering.
- Compare LLM responses using different configurations.

## 🛠️ Technologies Used

- Python
- Groq API
- LLMs
- VS Code
- Ubuntu Linux

## 1. Understanding System Role

System Role defines the behaviour, instructions and personality of an AI assistant.

Example:

```python
system_prompt = """
You are an expert Python teacher.
Teach Python concepts in simple English.
Provide practical examples and code.
Explain difficult concepts step by step.
"""
```

## 2. Understanding User Role

User Role contains the actual question or instruction provided to the AI.

```python
user_prompt = "Explain Python lists with examples."
```

## 3. Combining System and User Roles

```python
messages = [
    {
        "role": "system",
        "content": system_prompt
    },
    {
        "role": "user",
        "content": user_prompt
    }
]
```

## 4. Understanding Temperature

Temperature controls the randomness and variability of LLM responses.

| Temperature | Behaviour |
|---|---|
| 0.0 | More focused and consistent |
| 0.5 | Balanced responses |
| 1.0 | More varied and creative |

Example:

```python
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    temperature=0.5
)

print(response.choices[0].message.content)
```

## 5. System Role Experiments

Practiced different AI personalities and instructions.

### Python Teacher
- Explains Python concepts.
- Provides coding examples.
- Gives programming exercises.

### Technical Interviewer
- Asks technical questions.
- Evaluates answers.
- Provides feedback.

### English Teacher
- Corrects grammar.
- Improves sentence structure.

### Cricket Expert
- Explains cricket concepts.
- Provides factual analysis.

## 6. Temperature Experiments

Tested different temperature values with the same prompts.

- 0.0 — Focused and consistent responses.
- 0.5 — Balanced responses.
- 1.0 — More varied responses.

Observed how temperature affects generated responses.

## 7. Key Concepts Learned

| Concept | Description |
|---|---|
| System Role | Defines AI assistant behaviour |
| User Role | Contains user instructions |
| Prompt | Input provided to an LLM |
| Temperature | Controls response variability |
| Messages | Conversation input structure |
| Prompt Engineering | Designing effective prompts |

## 8. Practical Assignments

- Create a Python Learning Assistant.
- Create a Technical Interviewer.
- Experiment with different system instructions.
- Compare outputs at different temperatures.
- Observe changes in response style and creativity.

## 📂 Project Structure

```text
day2/
├── .venv/
├── .env
├── system_role.py
├── temperature.py
└── pyproject.toml
```

## ✅ Day 2 Checklist

- [x] System Role
- [x] User Role
- [x] Messages structure
- [x] Temperature
- [x] Different AI personalities
- [x] Prompt experiments
- [ ] Conversation history
- [ ] Multi-turn conversations

## 🎯 Outcome

Understood how System Role, User Role and Temperature influence LLM responses through practical experiments with Groq API.

**Next:** Conversation History, Multi-turn Chatbots and Prompt Engineering.

---

*AI Engineering Journey | Week 1 | Day 2*