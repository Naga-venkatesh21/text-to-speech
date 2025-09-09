import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty('voices')

# Set the voice (male or female)
engine.setProperty('voice', voices[1].id)  # 1 for female, 0 for male

engine.setProperty('rate', 150)
engine.setProperty('volume', 1)

text = "Hello, welcome to text to speech conversion using pyttsx3!"

engine.say(text)

engine.runAndWait()
