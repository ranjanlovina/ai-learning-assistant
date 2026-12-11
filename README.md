
# AI Learning Assistant

An AI-powered learning assistant built from scratch using Python, Gemini, and the Microsoft Learn Catalog API.

This project demonstrates fundamental agentic AI concepts, including function calling, dynamic tool selection, multi-tool execution, and graceful error handling, without using agent frameworks such as LangChain or LangGraph.

## Features

- Search Microsoft Learn training modules based on product, difficulty level, and role.
- Calculate total study hours based on daily study hours and duration.
- Automatically select appropriate tools based on user requests.
- Handle multiple tool calls within a single conversation round.
- Maintain message history throughout the tool execution loop.
- Handle malformed JSON, missing arguments, unknown functions, and unexpected API responses.
- Prevent unlimited execution using a maximum conversation round limit.

## Tech Stack

- Python
- Google Gemini
- OpenAI Python SDK (OpenAI-compatible API)
- Microsoft Learn Catalog API
- Requests
- Python-dotenv

## Architecture

```mermaid
flowchart TD
    A[User Request] --> B[Gemini LLM]
    B --> C{Tool Call Required?}
    C -->|Yes| D[Function Registry]
    D --> E[Search Courses]
    D --> F[Calculate Study Time]
    E --> G[Tool Results]
    F --> G
    G --> H[Update Message History]
    H --> B
    C -->|No| I[Final Response]
```

The agent uses a dictionary-based function registry to dynamically execute tools requested by the LLM.

Tool responses are appended to the message history using their corresponding tool call IDs. The LLM then processes these results to generate a final response.

## Available Tools

| Tool | Description |
|------|-------------|
| `search_courses` | Retrieves training modules from the Microsoft Learn Catalog API. |
| `calculate_study_time` | Calculates total study hours using daily study hours and number of days. |

## Project Structure

```text
function-calling/
├── function_calling.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ranjanlovina/ai-learning-assistant.git
cd ai-learning-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment.

Windows (Git Bash):

```bash
source venv/Scripts/activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using the provided template:

```bash
cp .env.example .env
```

Obtain a Gemini API key from Google AI Studio:

https://aistudio.google.com/apikey

Update the `.env` file:

```env
OPENAI_API_KEY=your_gemini_api_key_here
OPENAI_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
```

Never commit your actual API key to version control.

### 5. Run the application

```bash
python function_calling.py
```

Currently, user requests can be modified directly in the `messages` list inside `function_calling.py`.

## Example Use Cases

### Course Discovery

**User request:**

Find beginner courses for Power BI.

**Tool selected:**

`search_courses`

### Study Time Calculation

**User request:**

If I study 2.5 hours every day for 7 days, how many hours will I study in total?

**Response:**

You will study a total of 17.5 hours.

### Multiple Tool Execution

**User request:**

Find beginner Power BI courses and calculate my total study hours if I study 2.5 hours daily for 10 days.

**Tools selected:**

- `search_courses`
- `calculate_study_time`

The agent retrieves relevant training modules and calculates a total of 25 study hours.

## Error Handling

The current implementation handles:

- Invalid JSON arguments.
- Missing or incorrect function arguments.
- Unknown tool requests.
- External API request failures.
- Unexpected API response structures.
- Incomplete training module data.
- Maximum conversation round limits.

## Future Improvements

- Explicit input and argument validation.
- Structured JSON tool responses.
- LLM API error handling.
- Professional logging.
- Interactive command-line interface.
- Improved course search relevance.
- Automated unit and integration tests.
- Modular project architecture.

## Learning Objectives

This project was developed to understand the fundamentals of agentic AI before working with higher-level agent frameworks.

Key concepts explored:

- LLM API integration
- Function calling and tool schemas
- Dynamic function dispatch
- Agent execution loops
- Multi-tool orchestration
- Tool response handling
- Error handling and recovery

## Project Status

Version 0.1 — Working prototype under active development.
