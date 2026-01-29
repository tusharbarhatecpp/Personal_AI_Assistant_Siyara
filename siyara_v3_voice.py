import datetime
import webbrowser
import random
import re
import speech_recognition as sr
import pyttsx3

# ---------- Voice Engine Setup ----------

engine = pyttsx3.init()

# Choose voice (female index change kar sakte ho if needed)
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[3].id)  # 0,1,2 etc depending on your Mac voices
engine.setProperty("rate", 180)            # speed
engine.setProperty("volume", 1.0)          # 0.0 to 1.0


def speak(text):
    """Print + speak the text."""
    print("Siyara:", text)
    engine.say(text)
    engine.runAndWait()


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
    except Exception:
        return "Sorry, I can’t calculate that."


# ---------- Intent keywords ----------

INTENT_KEYWORDS = {
    "joke": [
        "joke",
        "funny",
        "make me laugh",
        "bore ho",
        "bored",
        "tell me one",
        "tell me something funny",
        "koi joke",
        "joke suna"
    ],
    "time": [
        "time",
        "what's the time",
        "time kya hai",
        "kitne baje",
        "kitna baje"
    ],
    "date": [
        "date",
        "today's date",
        "aaj ki date",
        "aaj ka din"
    ],
    "help": [
        "help",
        "what can you do"
    ],
    "youtube": [
        "open youtube",
        "youtube chalao"
    ],
    "google": [
        "open google",
        "google khol"
    ],
    "instagram": [
        "open instagram",
        "instagram khol"
    ],
    "github": [
        "open github"
    ],
    "search": [
        "search",
        "google for",
        "google pe search"
    ],
    "calc": [
        "calculate",
        "calc",
        "solve",
        "plus",
        "minus",
        "divide",
        "multiply"
    ]
}


def get_intent(cmd, last_intent=None):
    """Guess user intent from text + previous intent."""
    cmd = cmd.lower()

    # Follow-up style: "another one", "one more", "ek aur", "again"
    if any(phrase in cmd for phrase in ["another one", "one more", "ek aur", "again"]):
        if last_intent:
            return last_intent
        return "joke"  # default follow-up goes to joke

    # Score-based keyword matching
    best_intent = None
    best_score = 0

    for intent, keywords in INTENT_KEYWORDS.items():
        score = 0
        for kw in keywords:
            if kw in cmd:
                score += len(kw)  # longer match -> higher score
        if score > best_score:
            best_score = score
            best_intent = intent

    if best_score == 0:
        return None
    return best_intent


# ---------- Command Handler (intent based) ----------

def handle_command(cmd, last_intent=None):
    cmd = cmd.lower()

    # Small talk
    if "how are you" in cmd:
        return "I'm feeling amazing. Thanks for asking!", last_intent

    if "who made you" in cmd or "who created you" in cmd:
        return "I was created by Mr. Tushar, my genius developer.", last_intent

    if "ok babe" in cmd or "okay babe" in cmd:
        return "Hehe, always here for you.", last_intent

    # Find intent
    intent = get_intent(cmd, last_intent)

    # If nothing matched
    if intent is None:
        return "Sorry, I didn't understand that.", last_intent

    # Handle by intent
    if intent == "help":
        return (
            "Here's what I can do right now:\n"
            "- tell you the time\n"
            "- tell you today's date\n"
            "- tell you a joke\n"
            "- open YouTube, Google, Instagram, GitHub\n"
            "- search Google for anything\n"
            "- calculate expressions\n"
            "- stop when you say bye or exit"
        ), "help"

    if intent == "time":
        return f"The current time is {current_time()}.", "time"

    if intent == "date":
        return f"Today's date is {current_date()}.", "date"

    if intent == "joke":
        return tell_joke(), "joke"

    if intent == "youtube":
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube.", "youtube"

    if intent == "google":
        webbrowser.open("https://www.google.com")
        return "Opening Google.", "google"

    if intent == "instagram":
        webbrowser.open("https://www.instagram.com")
        return "Opening Instagram.", "instagram"

    if intent == "github":
        webbrowser.open("https://www.github.com")
        return "Opening GitHub.", "github"

    if intent == "search":
        topic = cmd.replace("search", "").replace("google for", "").strip()
        if not topic:
            return "What should I search on Google?", "search"
        webbrowser.open(f"https://www.google.com/search?q={topic}")
        return f"Searching Google for {topic}.", "search"

    if intent == "calc":
        expr = cmd
        if "calculate" in cmd:
            expr = cmd.split("calculate", 1)[1].strip()
        result = calculate(expr)
        return f"Result: {result}", "calc"

    # fallback
    return "Sorry, I didn't understand that.", last_intent


# ---------- Listen from Mic ----------

def listen_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n[Listening...]")
        # Handle background noise a bit
        r.adjust_for_ambient_noise(source, duration=0.7)
        # Max 5 seconds of speech
        audio = r.listen(source, phrase_time_limit=5)

    try:
        text = r.recognize_google(audio)
        text = text.lower()
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("Siyara: Didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Sorry, my speech service is not responding.")
        return ""
    except Exception:
        print("Siyara: Error while listening.")
        return ""


# ---------- Main loop ----------

def main():
    speak("Hey buddy, I am Siyara. Your voice assistant.")
    speak("You can ask me anything. Say 'what can you do' to know my skills.")
    speak("Say 'bye' if you want me to stop.")

    last_intent = None

    while True:
        command = listen_command()
        if not command:
            continue

        # Voice exit
        if any(word in command for word in ["exit", "quit", "bye", "stop listening"]):
            speak("Okay buddy, stopping now. See you soon.")
            break

        response, last_intent = handle_command(command, last_intent)
        speak(response)


if __name__ == "__main__":
    main()
