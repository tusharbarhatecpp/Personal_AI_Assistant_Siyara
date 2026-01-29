import datetime
import webbrowser
import random
import re

# ---------- Core Functions ----------

def current_time():
    return datetime.datetime.now().strftime('%I:%M %p')

def current_date():
    return datetime.datetime.now().strftime('%d %b %Y')

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "There are only 10 kinds of people in the world: those who understand binary and those who don’t.",
    "I would tell you a UDP joke, but you might not get it.",
]

def tell_joke():
    return random.choice(jokes)

def calculate(expression):
    try:
        return eval(expression)
    except:
        return "Sorry, I can’t calculate that."

# ---------- Command Handler ----------

def handle_command(cmd):
    cmd = cmd.lower()

    # Basic conversation
    if "how are you" in cmd:
        return "I'm feeling amazing. Thanks for asking!"

    if "who made you" in cmd or "who created you" in cmd:
        return "I was created by Mr.Tushar, my genius developer."
    # Help / What can you do
    if cmd in ["help", "what can you do", "what can you do?"]:
        return (
            "Here's what I can do right now:\n"
            "- tell you the time  (e.g., 'what is the time')\n"
            "- tell you today's date  (e.g., 'what is today's date')\n"
            "- tell you a joke  (e.g., 'tell me a joke')\n"
            "- open YouTube, Google, Instagram, GitHub\n"
            "- search Google  (e.g., 'search google for python tutorials')\n"
            "- calculate expressions  (e.g., 'calculate 25+75')\n"
            "- exit when you say bye / quit / exit"
        )
    # Time & date
    if "time" in cmd:
        return f"The current time is {current_time()}."

    if "date" in cmd:
        return f"Today's date is {current_date()}."

    # Jokes
    if "joke" in cmd:
        return tell_joke()

    # Open websites
    if "open youtube" in cmd:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."

    if "open google" in cmd:
        webbrowser.open("https://www.google.com")
        return "Opening Google."

    if "open instagram" in cmd:
        webbrowser.open("https://www.instagram.com")
        return "Opening Instagram."

    if "open github" in cmd:
        webbrowser.open("https://www.github.com")
        return "Opening GitHub."

    # Google search
    if "search" in cmd:
        topic = cmd.replace("search", "").replace("google for", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={topic}")
        return f"Searching Google for {topic}."

    # Calculator
    match = re.search(r"calculate (.+)", cmd)
    if match:
        expr = match.group(1)
        result = calculate(expr)
        return f"Result: {result}"

    return "Sorry, I didn't understand that."

# ---------- Main loop ----------

def main():
    print("Siyara v2: Hey Buddy, I'm upgraded and ready!")
    print("Type 'help' or 'what can you do' to see my skills.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Siyara: Bye babe, see you soon.")
            break

        response = handle_command(user_input)
        print("Siyara:", response)

if __name__ == "__main__":
    main()