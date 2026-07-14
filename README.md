# 🤖 Rule-Based AI Chatbot

## Project Overview

This project is a rule-based AI chatbot developed using Python. It responds to user messages by checking predefined keywords and returning suitable responses from a knowledge base. Instead of using machine learning or APIs, the chatbot relies on Python dictionaries, functions, loops, and conditional statements to simulate a simple conversation.

I built this project to strengthen my Python programming skills and to understand how a basic chatbot works before learning advanced AI and machine learning techniques.


## Features

* ✔ Interactive command-line chatbot
* ✔ Rule-based responses using predefined keywords
* ✔ Random responses for natural conversations
* ✔ Multiple conversation topics
* ✔ Friendly welcome and goodbye messages
* ✔ Handles greetings and casual conversations
* ✔ Answers questions about Python, AI, Machine Learning, GitHub, Flutter, HTML, CSS, and JavaScript
* ✔ Tells programming jokes
* ✔ Displays current date and time
* ✔ Stores and displays chat history
* ✔ Greets users by their name
* ✔ Performs simple mathematical calculations
* ✔ Input sanitization (converts text to lowercase and removes extra spaces)
* ✔ Exit commands such as **bye**, **exit**, **quit**, and **goodbye**
* ✔ Default response for unknown questions


## Technologies Used

* Python 3
* Random Module
* Datetime Module
* Dictionaries
* Lists
* Functions
* Loops
* Conditional Statements
* String Manipulation

---

## Project Structure

Rule-Based-AI-Chatbot/
│
├── chatbot.py
├── README.md
└── screenshots/
    ├── welcome.png
    ├── conversation.png
    └── history.png

## How It Works

The chatbot follows a simple rule-based approach.

1. The program displays a welcome message.
2. The user enters a message.
3. The input is converted to lowercase and extra spaces are removed.
4. The chatbot searches its knowledge base for matching keywords.
5. If a matching keyword is found, it selects a random response related to that topic.
6. If no keyword matches, a default response is displayed.
7. The chatbot also supports additional commands such as:

   * `history` to display previous conversations
   * `date` to show today's date
   * `time` to display the current time
   * `my name is ...` to greet the user by name
   * `calculate ...` to solve simple mathematical expressions
8. The conversation continues until the user types **bye**, **exit**, **quit**, or **goodbye**.

## Running the Project

Run the chatbot using:

python chatbot.py

## Example Conversation

🤖 Welcome to RuleBot

RuleBot:
Hello! I'm your friendly Rule-Based AI Chatbot.

You:
hello

RuleBot:
Hi there! How can I help you today?

You:
what is python

RuleBot:
Python is an easy-to-learn programming language used in AI,
web development, automation, and data science.

You:
my name is Kanza

RuleBot:
Nice to meet you, Kanza! 😊

You:
calculate 25 + 75

RuleBot:
The answer is 100

You:
tell me a joke

RuleBot:
Why do programmers prefer dark mode?
Because light attracts bugs!

You:
history

RuleBot:
(Displays previous conversation)

You:
bye

RuleBot:
Thank you for chatting with me.
Goodbye! Have a wonderful day.

## Screenshots

### Welcome Screen
(screenshots/welcome.png)

### Conversation
(screenshots/conversation.png)

### Chat History
(screenshots/history.png)

## Learning Outcomes

This project helped me learn:

* How rule-based chatbots work
* Organizing code using functions
* Using Python dictionaries as a knowledge base
* Processing user input
* Working with loops and conditional statements
* Generating random responses
* Using Python modules like `random` and `datetime`
* Building a simple command-line application
* Writing professional project documentation using Markdown
* Uploading and managing projects on GitHub

## Future Improvements

In the future, I plan to improve this project by:

* Adding more conversation topics
* Improving keyword matching
* Saving chat history to a file
* Creating a graphical user interface (GUI) using Tkinter
* Adding voice input and voice responses
* Connecting to weather and news APIs
* Using Natural Language Processing (NLP)
* Developing a machine learning version of the chatbot
* Integrating a database for storing conversations


## Author

**Kanza Razzaq**

Computer Science Student

COMSATS University Islamabad

## License

This project was developed for educational and learning purposes as part of my Python programming practice. It is open for learning, modification, and further improvement.
