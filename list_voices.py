import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)  # yaha 0 ki jagah apna index
engine.setProperty("rate", 180)            # thoda speed adjust
engine.setProperty("volume", 1.0)          # full volume

voices = engine.getProperty("voices")

for i, v in enumerate(voices):
    print(i, v.id)

