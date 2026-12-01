# Code Factory – Agentic Software Factory

## Overview

Code Factory is an AI-powered software development platform that uses multiple specialized AI agents to automate different stages of the software development lifecycle.

The system takes a project idea as input and coordinates different agents to understand requirements, design the system, generate code, perform validation, debug errors, and generate documentation.

## Features

- **Requirements Analysis:** Analyzes the user-provided project idea and identifies the requirements.
- **System Design:** Generates the system design based on the identified requirements.
- **Code Generation:** Generates source code for the proposed application.
- **File Generation:** Extracts the generated code and creates the required project files.
- **Code Validation:** Performs static validation of generated Python and JavaScript files.
- **Automatic Debugging:** Identifies syntax errors and attempts to fix them.
- **Documentation Generation:** Generates project documentation.
- **Interactive Interface:** Provides a Streamlit-based interface to interact with the system.

## Technology Stack

- Python
- Groq API
- OpenAI GPT-OSS 20B model
- Streamlit
- Pytest

## Project Structure

```text
Code_Factory/
│
├── backend/
│   ├── agents/
│   ├── orchestrator/
│   ├── tools/
│   └── llm.py
│
├── frontend/
│   └── app.py
│
├── projects/
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Marnia16/Code_Factory.git
cd Code_Factory
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

### 5. Run the Application

```bash
streamlit run frontend/app.py
```

Open the application in your browser at:

```text
http://localhost:8501
```

## Workflow

1. The user enters a software project idea through the Streamlit interface.
2. The Requirements Agent analyzes the project requirements.
3. The Design Agent prepares the system design.
4. The Coding Agent generates the source code.
5. The Code Generator extracts the code and creates project files.
6. The Testing Engine performs static code validation.
7. The Debugging Agent attempts to identify and fix errors.
8. The Documentation Agent generates project documentation.

## Future Enhancements

- Improve code generation accuracy and consistency.
- Introduce functional and integration testing.
- Improve automatic debugging and error recovery.
- Support additional programming languages and frameworks.
- Implement real-time monitoring of agent execution.

## Author

Marnia J

GitHub: https://github.com/Marnia16

---

This project is developed as part of an exploration of Agentic AI and automated software engineering.
