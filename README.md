# AI-Based Simple Chatbot Using Python

A beginner-level, text-based chatbot developed using Python. It accepts messages, matches supported inputs with predefined responses, and continues the conversation until the user types `exit`.

## Objectives
- Understand the structure of a text-based chatbot.
- Practise Python variables, functions, input/output, conditions and loops.
- Handle blank and unsupported inputs.
- Test different conversation scenarios.
- Maintain and submit the project using Git and GitHub.

## Features
- Greets the user by name.
- Responds to greetings, common questions, thanks and goodbyes.
- Handles uppercase/lowercase input and extra spaces.
- Prompts the user when a message is blank.
- Provides a fallback response for unsupported messages.
- Runs continuously until the `exit` command is entered.

## Technologies and concepts
- Python 3
- Visual Studio Code (or another Python IDE)
- Functions, variables, `input()`, `print()`, `if` / `elif` / `else`, `while`, `break`, string methods

No third-party Python packages are required.

## Project structure
```text
Simple-Python-Chatbot/
├── chatbot.py
├── README.md
├── requirements.txt
├── .gitignore
├── screenshots/
│   └── output.png
└── implementation_and_output.pdf
```

## Setup and run

### 1. Open the project folder
Open this folder in Visual Studio Code and open its terminal.

### 2. Create a virtual environment
```bash
python -m venv venv
```

### 3. Activate the virtual environment (Windows)
```bash
venv\Scripts\activate
```
If PowerShell blocks activation, select Command Prompt as the VS Code terminal and run the same command.

### 4. Run the chatbot
```bash
python chatbot.py
```

### 5. Save dependencies
```bash
pip freeze > requirements.txt
```
This project uses only Python's built-in features, so `requirements.txt` is expected to be empty.

## Sample execution
```text
================================
     Welcome to AI Chatbot!
================================
Please enter your name: Yashawini

Chatbot: Hello Yashawini! How can I help you?

You: Hi
Chatbot: Hello! How are you?

You: What is your name?
Chatbot: I am your Python Chatbot.

You: Thank you
Chatbot: You're welcome!

You: exit
Chatbot: Goodbye! Have a nice day.
```

## Testing checklist
Test greetings, uppercase and lowercase messages, common questions, thanks, blank input, unsupported questions and the `exit` command.

## GitHub repository
Create a **public** repository named `Simple-Python-Chatbot`.

Replace `YOUR_USERNAME` with your GitHub username:
```bash
git init
git add .
git commit -m "Initial chatbot project implementation"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/Simple-Python-Chatbot.git
git push -u origin main
```

For later updates:
```bash
git add .
git commit -m "Update chatbot implementation"
git push origin main
```

After pushing, copy the public repository URL and submit it as required.
