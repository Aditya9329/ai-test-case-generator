::: {align="center"}
🤖 AI Test Case Generator
Generate structured software test cases from natural-language requirements using a locally running LLM.
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Framework-1C3C3C?style=for-the-badge)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black?style=for-the-badge)
![Qwen](https://img.shields.io/badge/Model-Qwen%202.5%3A3B-6E56CF?style=for-the-badge)
:::
---
📌 Project Overview
AI Test Case Generator is a Python-based LLM application that takes
a software requirement written in natural language and generates
structured candidate test cases.
The application uses LangChain to connect to a locally running
Ollama model. The generated test cases contain a scenario, priority,
execution steps, and expected result.
This project demonstrates a practical introductory GenAI workflow:
accepting user input, preparing a prompt, invoking a local language
model, and presenting structured output.
✨ Key Features
Requirement-based generation --- accepts a software requirement
in natural language.
LLM-powered generation --- uses a locally running Qwen 2.5 model
through Ollama.
Structured test case output --- organizes generated cases into
identifiable fields.
Modular Python design --- separates the application entry point,
model setup, prompts, generation logic, and output schema.
Local model execution --- runs inference locally through Ollama
rather than requiring a hosted LLM API.
> **Note:** The generated cases are AI-produced suggestions. Review them
> against the actual business requirements before using them for formal
> testing.
🧰 Technologies Used
---
Technology                          Purpose
---
Python                              Application programming language
LangChain                           LLM application orchestration
Ollama                              Runs the language model locally
Qwen 2.5 (3B)                       Language model used for generation
Pydantic / structured schemas       Defines the expected test case
structure, where configured
uv                                  Python project and dependency
management
🏗️ Project Architecture
The application is organized into small modules, each with a specific
responsibility.
``` text
project-1-basic-llm/
│
├── app/
│   ├── __init__.py
│   ├── main.py          # Application entry point
│   ├── generator.py     # Test case generation logic
│   ├── model.py         # LLM initialization and configuration
│   ├── prompts.py       # Prompt templates and instructions
│   └── schemas.py       # Structured output schemas
│
├── src/
│   └── project_1_basic_llm/
│       └── __init__.py
│
├── .gitignore
├── .python-version
├── pyproject.toml       # Project metadata and dependencies
├── uv.lock              # Locked dependency versions
└── README.md
```
Module Responsibilities
---
File                                Responsibility
---
`main.py`                           Collects the requirement and starts
the generation workflow
`generator.py`                      Coordinates prompt/model invocation
and test case generation
`model.py`                          Initializes and configures the
local chat model
`prompts.py`                        Contains the instructions and
prompt templates sent to the model
`schemas.py`                        Defines the expected structure of
generated test cases
`pyproject.toml`                    Defines project configuration and
dependencies
`uv.lock`                           Records resolved dependency
versions for reproducible setup
🔄 Application Workflow
``` mermaid
flowchart TD
    A[User enters software requirement] --> B[Application entry point]
    B --> C[Generator module]
    C --> D[Prepare prompt]
    D --> E[LangChain]
    E --> F[Ollama local runtime]
    F --> G[Qwen 2.5 3B model]
    G --> H[Generated test case data]
    H --> I[Structured output]
    I --> J[Display test cases]
```
The user enters a software requirement.
The application passes the requirement to the generation logic.
The prompt template provides instructions to the LLM.
LangChain invokes the Qwen 2.5 model through Ollama.
The generated test cases are organized into the expected fields.
The application displays the results in the terminal.
⚙️ Prerequisites
Install the following before running the project:
Python version specified by the project's `.python-version` file.
uv for dependency management.
Ollama installed and available on your
machine.
The `qwen2.5:3b` model downloaded in Ollama.
🚀 Installation & Setup
1. Clone the repository
``` bash
git clone https://github.com/Aditya9329/ai-test-case-generator.git
cd ai-test-case-generator
```
2. Install project dependencies
``` bash
uv sync
```
This creates or updates the project environment using `pyproject.toml`
and `uv.lock`.
3. Download the Ollama model
``` bash
ollama pull qwen2.5:3b
```
Make sure the Ollama service is running before starting the application.
▶️ Run the Application
From the project root, run:
``` bash
uv run python -m app.main
```
When prompted, enter a software requirement. For example:
``` text
Enter software requirement: login functionality
```
The application will generate and display test cases in the terminal.
> If you already activated the project's virtual environment and
> installed dependencies, you can also run `python -m app.main`.
🧪 Sample Input
``` text
login functionality
```
📄 Sample Generated Output
The following is based on the application's observed terminal output for
the sample login requirement.
TC001 --- Login with valid credentials
---
Field                               Generated value
---
Priority                            High
Steps                               Open login page → Enter username →
Enter valid password → Click login
Expected result                     User successfully logs in
TC002 --- Login with invalid username
---
Field                               Generated value
---
Priority                            High
Steps                               Open login page → Enter invalid
username → Enter valid password →
Click login
Expected result                     Error message is displayed for
invalid username
TC003 --- Login with invalid password
---
Field                               Generated value
---
Priority                            High
Steps                               Open login page → Enter valid
username → Enter invalid password →
Click login
Expected result                     Error message is displayed for
invalid password
TC004 --- Login with blank username
---
Field                               Generated value
---
Priority                            Medium
Steps                               Open login page → Enter blank
username → Enter valid password →
Click login
Expected result                     Error message is displayed for
blank username
🎯 What This Project Demonstrates
Building a basic LLM-powered Python application.
Connecting LangChain to a locally hosted model through Ollama.
Designing prompts for a software-testing use case.
Organizing application code into reusable modules.
Defining a structured format for generated test cases.
🔮 Future Enhancements
Potential next improvements:
Export generated test cases to CSV or Excel.
Add more requirement types and negative test scenarios.
Add input validation and clearer error handling.
Build a simple web interface.
Add evaluation checks for relevance, completeness, and consistency.
Add support for additional local or hosted LLMs.
👨‍💻 Author
Aditya
This project is part of my hands-on learning journey in Generative AI
and AI Engineering, building on my experience in software testing and
automation.
---
::: {align="center"}
⭐ If you find this project useful, consider giving the repository a
star!
:::
