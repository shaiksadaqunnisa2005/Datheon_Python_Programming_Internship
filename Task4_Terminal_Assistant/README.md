# Task 4: Rule-Based Interactive Terminal Assistant

## About
A Python-based interactive chatbot that responds to user messages using predefined rules, keywords, and regular expressions.

## Features
- Responds to greetings such as hello, hi, and hey.
- Provides business hours based on the current day.
- Answers product-related FAQs.
- Provides information about delivery, returns, payment, and warranty.
- Uses regular expressions to identify keywords.
- Handles unknown questions with fallback responses.
- Supports bye, exit, and quit commands.
- Handles empty user input.

## Technologies Used
- Python 3
- re module
- datetime module

## How to Run
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python terminal_assistant.py
```

4. Type a question and read the assistant's response.
5. Type `bye`, `exit`, or `quit` to end the conversation.

## Sample Test Cases

| User Input | Expected Response |
|---|---|
| hello | Greeting message |
| delivery | Standard delivery information |
| warranty | One-year warranty information |
| business hours | Today's business hours |
| bye | Goodbye message |

## Python Concepts Used
- Functions
- Dictionaries
- Conditional statements
- Loops
- Regular expressions
- String handling
- Date and time handling

## Learning Outcomes
Learned how to build a rule-based chatbot using Python, recognize keywords with regular expressions, manage user conversations, and provide appropriate responses.
