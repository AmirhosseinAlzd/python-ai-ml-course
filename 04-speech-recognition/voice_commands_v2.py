import speech_recognition as sr 
import pyttsx3
import random

r = sr.Recognizer()
dataframe = {
    "hello": ['hello', "hey", "welcome to app"],
    "hey": ['hello', "hey", "welcome to app"],
    "hi": ['hello', "hey", "welcome to app"],
    "pc": ['hello', "hey", "welcome to app"],
    "bye": ['bye', 'have a nice day', "goodbye"],
    "goodbye": ['bye', 'have a nice day', "goodbye"],
}

def check(inp):
    data = inp.split(" ")
    for i in data:
        for j in dataframe.keys():
            if i == j:
                return j

def textprocess(inp):
    if inp in dataframe.keys():
        data = dataframe[inp]
        return random.choice(data)

# Initialize the text-to-speech engine outside the loop
engine = pyttsx3.init()

while True:
    try:
        with sr.Microphone() as source2:
            r.adjust_for_ambient_noise(source2, duration=0.2)
            audio2 = r.listen(source2)
            MyText = r.recognize_google(audio2)
            MyText = MyText.lower()
            print("Did you say ", MyText)
            MyText2 = check(MyText)
            data = textprocess(MyText2)
            engine.say(data)  # Use the initialized engine
            engine.runAndWait()
    except sr.RequestError as e:
        print("Could not request results; {0}".format(e))
    except sr.UnknownValueError:
        print("Unknown error occurred")
