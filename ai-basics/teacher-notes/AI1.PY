import pyttsx3

engine = pyttsx3.init()
text = 'Hello Amirali'
engine.say(text)
engine.runAndWait()
