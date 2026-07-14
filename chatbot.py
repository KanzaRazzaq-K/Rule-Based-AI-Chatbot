import random

KNOWLEDGE_BASE = {

    "greeting": {
        "triggers": [
            "hello", "hi", "hey",
            "good morning",
            "good afternoon",
            "good evening"
        ],
        "responses": [
            "Hello! 😊 Nice to meet you.",
            "Hi there! How can I help you today?",
            "Hey! Welcome. What would you like to know?"
        ]
    },

    "how_are_you": {
        "triggers": [
            "how are you",
            "how are you doing",
            "how's it going"
        ],
        "responses": [
            "I'm doing great! Thanks for asking. 😊",
            "Everything is running perfectly.",
            "I'm always ready to help!"
        ]
    },

    "name": {
        "triggers": [
            "your name",
            "who are you",
            "what is your name"
        ],
        "responses": [
            "My name is RuleBot.",
            "I'm RuleBot, your rule-based AI chatbot.",
            "You can call me RuleBot."
        ]
    },

    "creator": {
        "triggers": [
            "who made you",
            "who created you",
            "your developer",
            "your creator"
        ],
        "responses": [
            "I was created by Kanza Razzaq as a Python learning project.",
            "Kanza Razzaq developed me to practice Python programming.",
            "My developer is Kanza Razzaq."
        ]
    },

    "python": {
        "triggers": [
            "python",
            "what is python",
            "python language",
            "tell me about python",
            "python used for"
        ],
        "responses": [
            "Python is an easy-to-learn programming language used in AI, web development, automation, and data science.",
            "Python is one of the world's most popular programming languages because of its simplicity.",
            "Python is widely used for Artificial Intelligence, Machine Learning, web applications, and automation."
        ]
    },

    "artificial_intelligence": {
        "triggers": [
            "what is ai",
            "ai",
            "artificial intelligence",
            "define ai"
        ],
        "responses": [
            "Artificial Intelligence is the ability of computers to perform tasks that normally require human intelligence.",
            "AI allows machines to learn, solve problems, recognize patterns, and make decisions.",
            "Artificial Intelligence helps computers think and perform tasks intelligently."
        ]
    },

    "machine_learning": {
        "triggers": [
            "machine learning",
            "ml",
            "what is machine learning"
        ],
        "responses": [
            "Machine Learning is a branch of Artificial Intelligence where computers learn from data instead of being programmed for every task.",
            "Machine Learning helps computers improve their performance through experience."
        ]
    },

    "flutter": {
        "triggers": [
            "flutter",
            "what is flutter"
        ],
        "responses": [
            "Flutter is Google's framework for building Android, iOS, Web, and Desktop applications from a single codebase.",
            "Flutter allows developers to create beautiful apps using the Dart programming language."
        ]
    },

    "github": {
        "triggers": [
            "github",
            "what is github",
            "git",
            "version control"
        ],
        "responses": [
            "GitHub is a platform where developers store and share their code using Git.",
            "GitHub helps developers collaborate, manage projects, and track code changes."
        ]
    },

    "html": {
        "triggers": [
            "html",
            "what is html"
        ],
        "responses": [
            "HTML stands for HyperText Markup Language. It is used to create the structure of web pages.",
            "HTML defines headings, paragraphs, images, tables, forms, and other webpage elements."
        ]
    },

    "css": {
        "triggers": [
            "css",
            "what is css"
        ],
        "responses": [
            "CSS stands for Cascading Style Sheets. It is used to design and style web pages.",
            "CSS controls colors, layouts, fonts, spacing, and animations."
        ]
    },

    "javascript": {
        "triggers": [
            "javascript",
            "js",
            "what is javascript"
        ],
        "responses": [
            "JavaScript makes websites interactive by adding dynamic behavior.",
            "JavaScript is commonly used to build interactive web applications."
        ]
    },

    "joke": {
        "triggers": [
            "joke",
            "make me laugh",
            "funny"
        ],
        "responses": [
            "Why do programmers prefer dark mode? Because light attracts bugs! 😄",
            "Why do Java developers wear glasses? Because they don't C#! 😂",
            "Debugging is like being a detective in a crime movie where you're also the criminal."
        ]
    },

    "weather": {
        "triggers": [
            "weather",
            "temperature",
            "is it raining"
        ],
        "responses": [
            "Sorry, I can't check live weather because I'm not connected to the internet.",
            "I wish I could tell you the weather, but I don't have live weather data."
        ]
    },

    "thanks": {
        "triggers": [
            "thanks",
            "thank you",
            "thankyou"
        ],
        "responses": [
            "You're welcome! 😊",
            "Happy to help!",
            "Anytime! Have a great day."
        ]
    },

    "help": {
        "triggers": [
            "help",
            "what can you do",
            "capabilities"
        ],
        "responses": [
            "I can answer questions about Python, AI, Machine Learning, GitHub, Flutter, HTML, CSS, JavaScript, tell jokes, and have simple conversations.",
            "Try asking me about programming, AI, or ask me to tell you a joke!"
        ]
    }
}

EXIT_COMMANDS = [
    "bye",
    "goodbye",
    "exit",
    "quit",
    "see you"
]

FALLBACK_RESPONSES = [
    "Sorry, I don't understand that yet. Could you ask something else?",
    "I'm still learning. Please ask me about Python, AI, GitHub, Flutter, HTML, CSS, JavaScript, or tell me to tell a joke.",
    "I couldn't find an answer for that question.",
    "Can you rephrase your question?"
]

def sanitize(user_input):
    """
    Cleans the user's input before processing.
    """
    return user_input.lower().strip()

def match_intent(user_input):
    """
    Searches the knowledge base for a matching trigger.
    Returns a random response if a match is found.
    """

    for intent, data in KNOWLEDGE_BASE.items():

        for trigger in data["triggers"]:

            # Exact match
            if user_input == trigger:
                return random.choice(data["responses"])

            # Trigger appears in user sentence
            if trigger in user_input:
                return random.choice(data["responses"])

            # User enters only one important keyword
            words = user_input.split()
            if trigger in words:
                return random.choice(data["responses"])

    return None

def get_response(user_input):
    """
    Returns the chatbot's response.
    """

    answer = match_intent(user_input)

    if answer:
        return answer

    return random.choice(FALLBACK_RESPONSES)

def show_welcome():
    """
    Displays the welcome screen.
    """

    print("\n🤖Welcome to RuleBot")
    print("Hello! I'm your friendly Rule-Based AI Chatbot.")
    print()
    print("You can ask me about:")
    print("• Python")
    print("• Artificial Intelligence")
    print("• Machine Learning")
    print("• GitHub")
    print("• Flutter")
    print("• HTML")
    print("• CSS")
    print("• JavaScript")
    print("• Weather")
    print("• Jokes")
    print()
    print("Type 'bye' or 'exit' anytime to end the conversation.")

def show_goodbye():
    """
    Displays the goodbye message.
    """

    print()
    print("RuleBot: Thank you for chatting with me. 😊")
    print("RuleBot: Goodbye! Have a wonderful day.")
    print()

chat_history = []

def save_chat(user_message, bot_message):
    """
    Stores conversation history.
    """
    chat_history.append({
        "You": user_message,
        "RuleBot": bot_message
    })


def show_history():
    """
    Prints the conversation history.
    """

    if len(chat_history) == 0:
        print("No conversation history available.")
        return

    print("\nChat History\n")

    for conversation in chat_history:
        print("You:", conversation["You"])
        print("RuleBot:", conversation["RuleBot"])
        print()

def run_chatbot():

    show_welcome()

    while True:

        user_input = input("\nYou: ")

        clean_input = sanitize(user_input)

        if clean_input == "":
            print("RuleBot: Please type something so I can help you.")
            continue

        if clean_input in EXIT_COMMANDS:
            show_goodbye()
            break

        if clean_input == "history":
            show_history()
            continue

        if clean_input == "date":
            from datetime import date
            print(f"RuleBot: Today's date is {date.today()}")
            continue

        if clean_input == "time":
            from datetime import datetime
            current_time = datetime.now().strftime("%I:%M:%S %p")
            print(f"RuleBot: Current time is {current_time}")
            continue

        if clean_input.startswith("my name is"):

            name = user_input[10:].strip()

            if name != "":
                reply = f"Nice to meet you, {name}! 😊"
            else:
                reply = "I couldn't catch your name."

            print("RuleBot:", reply)
            save_chat(user_input, reply)
            continue

        if clean_input.startswith("calculate"):

            expression = user_input[9:].strip()

            try:
                result = eval(expression)
                reply = f"The answer is {result}"
            except:
                reply = "Sorry, I couldn't calculate that."

            print("RuleBot:", reply)
            save_chat(user_input, reply)
            continue

        reply = get_response(clean_input)

        print("RuleBot:", reply)

        save_chat(user_input, reply)

if __name__ == "__main__":

    run_chatbot()