AI Test Case Generator — End-to-End Project Documentation
1. Project Overview
Project name: AI Test Case Generator  
Repository/folder: `project-1-basic-llm`
The AI Test Case Generator is a basic Large Language Model (LLM) application that accepts a software requirement in natural language and uses a locally running language model to generate candidate software test cases.
The project demonstrates an end-to-end introductory LLM application workflow using Python, LangChain, and Ollama. It is intended as a learning and portfolio project, and its generated test cases should be reviewed by a tester before being used in real testing.
2. Problem Statement
Writing test cases from requirements is a recurring software testing activity. It requires understanding the requirement, identifying scenarios, and describing steps and expected results.
This project explores how an LLM can assist with the initial drafting of test cases from a short natural-language requirement. It does not replace requirement analysis, tester judgement, or test review.
3. Project Objectives
Accept a software requirement from the user.
Send the requirement to a locally hosted LLM through LangChain.
Use a prompt to guide the model toward generating test cases.
Represent the expected test-case information using the project's schema.
Display the generated result in the terminal.
Keep the application code separated into focused modules.
4. Technology Stack
Technology	Purpose
Python	Application programming language
LangChain	LLM integration and prompt/application workflow
Ollama	Runs the language model locally
Qwen 2.5 3B	Local language model used by this project
Model configuration used during development: `qwen2.5:3b`
The model is served locally by Ollama. The application does not require a hosted OpenAI API for this configured workflow.
5. End-to-End Workflow
The application follows this high-level sequence:
The user starts the application.
The application asks for a software requirement.
The requirement is passed to the test-case generation function.
The generation logic uses the prompt instructions and configured chat model.
LangChain sends the prompt and requirement to the local Ollama model.
The model generates candidate test-case content.
The application returns and displays the generated result.
```text
User
  |
  v
Enter software requirement
  |
  v
app/main.py
  |
  v
app/generator.py
  |
  +------> app/prompts.py
  |          Prompt instructions/template
  |
  +------> app/model.py
             LangChain + Ollama model
                  |
                  v
             Qwen 2.5 3B
                  |
                  v
          Generated test-case content
                  |
                  v
             Terminal output
```
The diagram describes the intended responsibility of each module. Exact internal calls should be checked against the current source code if the implementation changes.
6. Project Structure
```text
project-1-basic-llm/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── generator.py
│   ├── model.py
│   ├── prompts.py
│   └── schemas.py
│
├── src/
│   └── project_1_basic_llm/
│       └── __init__.py
│
├── requirements.txt
├── README.md
└── .gitignore
```
Module responsibilities
File	Responsibility
`app/main.py`	Application entry point. Collects the requirement and displays the generated result.
`app/generator.py`	Coordinates the test-case generation workflow.
`app/model.py`	Creates/configures the LangChain chat model connected to Ollama.
`app/prompts.py`	Holds the prompt instructions/template used to guide generation.
`app/schemas.py`	Defines the expected structure for test-case data.
`app/__init__.py`	Marks app as a Python package.
`requirements.txt`	Lists Python dependencies required by the project.
`.gitignore`	Specifies files and folders Git should ignore.
`README.md`	Provides the repository's main introduction and setup instructions.
The `.venv/`, `__pycache__/`, and compiled Python files are local/generated artifacts and should not be committed to Git.
7. Prerequisites
Before running the application, make sure you have:
Python installed.
Git installed (only needed to clone or manage the repository).
Ollama installed and available on your machine.
The model `qwen2.5:3b` downloaded in Ollama.
The project dependencies installed.
Check Python:
```powershell
python --version
```
Check Ollama:
```powershell
ollama --version
```
Check that the model is available:
```powershell
ollama list
```
If the model is not listed, download it:
```powershell
ollama pull qwen2.5:3b
```
8. Setup Instructions
Step 1 — Open the project folder
```powershell
cd path	o\project-1-basic-llm
```
Replace the example path with the location where the project is saved.
Step 2 — Create a virtual environment
```powershell
python -m venv .venv
```
Step 3 — Activate the virtual environment
```powershell
.\.venv\Scripts\Activate.ps1
```
If PowerShell blocks activation because of its execution policy, follow your organization's or machine administrator's approved Python environment guidance rather than changing security settings blindly.
Step 4 — Install dependencies
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```
Step 5 — Make sure Ollama is running
Ollama must be running locally and the configured model must be available before the application invokes it.
9. Run the Application
From the project root, run:
```powershell
python -m app.main
```
Enter a requirement when prompted. For example:
```text
Enter software requirement: login functionality
```
The application then sends the requirement through its generation workflow and prints the model's response.
10. Example Input and Observed Output
Example input
```text
login functionality
```
Example generated test cases
The following is a simplified representation of the output observed during project testing. It is included to illustrate the kind of content produced; model responses may vary between runs.
Test Case ID	Scenario	Priority	Expected Result
TC001	Login with valid credentials	High	User successfully logs in.
TC002	Login with invalid username	High	An error message is displayed for the invalid username.
TC003	Login with invalid password	High	An error message is displayed for the invalid password.
TC004	Correct username with invalid password	High	An error message is displayed for the invalid password.
TC005	Login with correct username and correct password	High	User successfully logs in.
TC006	Login with correct username and correct password (labelled edge case)	Medium	User successfully logs in.
> **Important:** This example reflects an observed run, not a guarantee that every run will return the same test cases or wording.
11. Output Review and Quality Considerations
LLM-generated test cases are drafts. They must be validated against the actual requirement and acceptance criteria.
During review of the example output, the following issues were identified:
TC001 and TC005 describe substantially the same valid-login scenario.
TC003 and TC004 overlap because both cover an invalid password.
TC006 is labelled as an edge case, but its expected result and scenario do not establish a distinct edge condition.
The example has limited coverage of cases such as empty username/password fields, account lockout, and password masking.
These observations are useful because they show why model output should not be treated as automatically correct.
Recommended manual review checklist
Does each test case map to a requirement or acceptance criterion?
Are test cases meaningfully distinct?
Are positive, negative, boundary, and validation scenarios considered?
Are the steps clear and executable?
Is each expected result specific and verifiable?
Are priorities justified?
Are assumptions and missing requirement details identified?
12. Current Scope
The current project is a basic terminal-based LLM application. Its demonstrated scope is:
One natural-language requirement entered by the user.
Local model invocation through Ollama and LangChain.
Prompt-guided test-case generation.
Display of the generated response in the terminal.
Do not describe features such as automatic browser execution, Jira integration, file upload, a web interface, evaluation dashboards, or guaranteed duplicate removal as implemented unless they are added and verified in the code.
13. Current Limitations
Generated content can contain duplicate or overlapping test cases.
Coverage may be incomplete if the input requirement is brief or ambiguous.
The model may make assumptions that are not present in the requirement.
Output quality can vary between model runs.
Generated test cases require manual review.
The current workflow is a basic terminal application rather than a complete test-management or automation platform.
14. Future Enhancements
Potential improvements for future versions include:
Improve prompt instructions to request positive, negative, boundary, and validation scenarios.
Strengthen structured output handling and validate required fields.
Add duplicate detection and test-case quality checks.
Allow users to provide detailed requirements or acceptance criteria.
Export generated test cases to CSV or Excel.
Add automated evaluation using a curated set of requirements and expected test cases.
Add a simple API or user interface.
Explore integration with test-management tools after the core generation quality is reliable.
These are proposed enhancements, not current project capabilities.
15. Troubleshooting
Ollama command is not recognized
Confirm Ollama is installed and available in the terminal. Reopen the terminal after installation if needed.
Model is not available
Run:
```powershell
ollama list
```
If `qwen2.5:3b` is missing, run:
```powershell
ollama pull qwen2.5:3b
```
Application cannot connect to Ollama
Confirm the Ollama application/service is running locally, then retry the application.
Python dependency import error
Activate the project's virtual environment and reinstall dependencies:
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
If the error continues, check the missing package name and the dependency versions in `requirements.txt`.
16. Git and GitHub
To review the current changes:
```bash
git status
```
To stage the documentation file:
```bash
git add END_TO_END_PROJECT_DOCUMENTATION.md
```
To commit:
```bash
git commit -m "Add end-to-end project documentation"
```
To push the commit:
```bash
git push
```
Run these commands from the repository root. If the file has a different name or is saved in another folder, adjust the git add path.
17. Key Learning Outcomes
Through this project, the developer practises:
Building a Python application with separate modules.
Connecting a locally hosted LLM through Ollama.
Using LangChain as the LLM integration layer.
Guiding model responses with prompt instructions.
Passing user input through an application workflow.
Reviewing generated test cases for duplication and coverage gaps.
Documenting setup, execution, limitations, and future improvements.
18. Conclusion
The AI Test Case Generator is an introductory end-to-end LLM application that demonstrates how a natural-language software requirement can be passed to a locally hosted model and turned into draft test cases.
Its main value is demonstrating the integration workflow and identifying the need for human review of generated output. It is a foundation that can be extended with stronger structured output validation, quality evaluation, duplicate
