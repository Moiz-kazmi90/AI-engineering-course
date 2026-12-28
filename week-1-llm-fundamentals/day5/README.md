# AI-Powered Resume Parser & Job Matching System

An AI-powered resume screening system that extracts structured information from resumes, analyzes job descriptions, evaluates candidate suitability, and ranks candidates based on their compatibility with a job role.

Built using Python, Groq API, Pydantic, and Large Language Models (LLMs).

---

## Project Overview

Recruiters often receive hundreds of resumes for a single job opening. Manually reviewing each resume takes considerable time and effort.

This project automates the initial resume screening process using AI.

The system:
- Analyzes job descriptions and extracts important requirements.
- Reads resumes in PDF and DOCX formats.
- Extracts candidate information using an LLM.
- Compares candidate profiles against job requirements.
- Generates a matching score.
- Identifies matching and missing skills.
- Ranks candidates and displays the top and lowest-performing matches.

## Features

### 1. Job Description Analysis
- Extracts job roles and responsibilities.
- Identifies required and preferred skills.
- Extracts educational requirements.
- Identifies minimum experience requirements.
- Converts unstructured job descriptions into structured JSON.

### 2. Resume Parsing
- Supports PDF and DOCX resume formats.
- Extracts candidate name, email, and phone number.
- Identifies technical skills.
- Extracts professional experience and internships.
- Extracts education, projects, and certifications.
- Estimates total professional experience when available.

### 3. AI-Based Candidate Matching
- Compares candidate resumes with job descriptions.
- Calculates an overall compatibility score.
- Identifies matching skills.
- Highlights missing important skills.
- Evaluates experience requirements.
- Generates a concise recruitment verdict.

### 4. Candidate Ranking
- Processes multiple resumes automatically.
- Sorts candidates by matching score.
- Displays the top 2 candidates.
- Displays the lowest 2 candidates.

### 5. Structured Data Validation
- Uses Pydantic models to validate extracted information.
- Generates JSON schemas for structured LLM responses.
- Handles missing information using optional fields and default values.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | Access to Large Language Models |
| GPT-OSS-20B | AI model used for extraction and matching |
| Pydantic | Data validation and structured outputs |
| python-dotenv | Environment variable management |
| pypdf | Extracting text from PDF files |
| python-docx | Reading DOCX documents |
| pathlib | File and directory management |
| json | JSON data processing |
| time | Managing delays between API requests |

---

## Project Architecture

```text
Resume Parser System
│
├── Job Description
│       │
│       ▼
│   Job Description Analysis
│       │
│       ▼
│   Structured Job Data
│
├── Resume Folder
│       │
│       ▼
│   PDF / DOCX Reader
│       │
│       ▼
│   Resume Text Extraction
│       │
│       ▼
│   AI Resume Parser
│       │
│       ▼
│   Structured Candidate Data
│       │
│       ▼
│   Job-Resume Matching
│       │
│       ▼
│   Matching Score & Details
│       │
│       ▼
│   Candidate Ranking
│       │
│       ▼
│   Top 2 / Lowest 2 Candidates
```

---

## Requirements

Before running the project, make sure you have:

- Python 3.10 or later
- uv package manager
- Groq API key
- VS Code or another Python IDE
- Basic knowledge of Python and virtual environments

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd week-1-llm-fundamentals/day5
```

### 2. Create a Virtual Environment

Using uv:

```bash
uv venv
```

Activate the environment on Linux/macOS:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
uv add groq pydantic python-dotenv pypdf python-docx
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from:

https://console.groq.com/keys

**Important:** Never upload your `.env` file or expose your API key on GitHub.

Add the following to `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

### 5. Prepare Resume Files

Create a folder named `resumes` inside the project directory.

```text
day5/
│
├── resume_parser.py
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
│
└── resumes/
    ├── candidate1.pdf
    ├── candidate2.pdf
    ├── candidate3.docx
    └── candidate4.pdf
```

Place candidate resumes inside the `resumes` folder.

Supported formats:
- `.pdf`
- `.docx`

---

## How to Run

Make sure your virtual environment is activated.

Run:

```bash
python resume_parser.py
```

The system will:

1. Analyze the predefined job description.
2. Read all supported resumes from the `resumes` directory.
3. Extract candidate information using the Groq API.
4. Compare each resume against the job requirements.
5. Generate matching scores and recruitment details.
6. Sort candidates based on their scores.
7. Display the top 2 and lowest 2 candidates.

---

## Expected Output

Example output (illustrative):

```text
None

['Bachelor’s degree in Computer Science or related STEM fields']

Processing: candidate1.pdf

Score: 87.5

Processing: candidate2.pdf

Score: 72.0

Processing: candidate3.docx

Score: 91.0

TOP 2 CANDIDATES

Candidate 3 - 91.0 %
Candidate 1 - 87.5 %

LOWEST 2 CANDIDATES

Candidate 2 - 72.0 %
```

*Note: Actual scores and extracted information depend on resume content and LLM responses.*

---

## Core Concepts Practiced

This project demonstrates practical implementation of:

- Large Language Models (LLMs)
- Prompt Engineering
- System and User Messages
- Structured LLM Outputs
- JSON Schema Generation
- Pydantic Data Models
- Resume Information Extraction
- Document Processing
- PDF and DOCX Parsing
- AI-Based Information Matching
- API Integration
- Environment Variables
- Python File Handling
- Candidate Ranking and Sorting

---

## Future Improvements

Potential improvements for future versions:

- Build a web interface using Streamlit or React.
- Add support for more document formats.
- Implement asynchronous API processing.
- Add database integration for candidate management.
- Generate detailed candidate evaluation reports.
- Improve matching accuracy with semantic embeddings.
- Implement Retrieval-Augmented Generation (RAG).
- Add human review and approval before recruitment decisions.

---

## Important Notes

- This project is an AI-assisted resume screening prototype, not a complete recruitment platform.
- Matching scores are LLM-generated estimates, not objective measures of candidate quality.
- AI-generated evaluations should always be reviewed by a human recruiter.
- Candidate information should be handled securely and with appropriate consent.

---

## Author

**Syed Muhammad Moiz Kazmi**

Aspiring Software Engineer | AI Engineering | DevOps & Cloud

GitHub: https://github.com/Moiz-kazmi90

---

*Part of my independent AI Engineering learning roadmap.*