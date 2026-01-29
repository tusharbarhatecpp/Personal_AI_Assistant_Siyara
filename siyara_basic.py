import datetime
import webbrowser
import random

# ---------- Helper functions ----------

def get_time():
    """Current time as a nice string."""
    return datetime.datetime.now().strftime('%I:%M %p')

def get_date():
    """Today's date as a nice string."""
    return datetime.datetime.now().strftime('%d %b %Y')

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "There are only 10 kinds of people in the world: those who understand binary and those who don’t.",
    "I would tell you a UDP joke, but you might not get it.",
]

def tell_joke():
    """Return a random joke."""
    return random.choice(jokes)

# ---------- Main assistant loop ----------

def main():
    print("Siyara: Hi, I am your assistant.")
    print("Siyara: Type 'help' to see what I can do.\n")

    while True:
        command = input("You: ").strip().lower()

        # Agar user kuch nahi type kare, skip
        if not command:
            continue

        # Exit commands
        if command in ("exit", "quit", "bye"):
            print("Siyara: Bye! See you later.")
            break

        # Help
        elif command == "help":
            print("Siyara: I can do these things right now:")
            print("  - time          : tell the current time")
            print("  - date          : tell today's date")
            print("  - joke          : tell you a joke")
            print("  - open youtube  : open YouTube in your browser")
            print("  - open google   : open Google in your browser")
            print("  - exit / quit / bye")
        
        # Time
        elif "time" in command:
            print("Siyara:", "Current time is", get_time())

        # Date
        elif "date" in command:
            print("Siyara:", "Today's date is", get_date())

        # Joke
        elif "joke" in command:
            print("Siyara:", tell_joke())

        # Open YouTube
        elif "open youtube" in command:
            print("Siyara: Opening YouTube in your browser.")
            webbrowser.open("https://www.youtube.com")

        # Open Google
        elif "open google" in command:
            print("Siyara: Opening Google in your browser.")
            webbrowser.open("https://www.google.com")

        # Unknown command
        else:
            print("Siyara: Sorry, I don't understand that yet.")

if __name__ == "__main__":
    main()
