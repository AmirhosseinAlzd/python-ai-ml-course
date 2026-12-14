import speech_recognition as sr
import pyttsx3 as py 


def speaking(text):
    engine = py.init()
    engine.say(text)
    engine.runAndWait()



# Initialize the recognizer
recognizer = sr.Recognizer()



while True:
# Use the default microphone as the audio source
        with sr.Microphone() as source:
                print("Listening...")

                # Adjust for ambient noise
                recognizer.adjust_for_ambient_noise(source)

                # Listen to the user's input
                audio = recognizer.listen(source)

                print("printting...")

                try:
                        # Recognize speech using Google Speech Recognition
                        text = recognizer.recognize_google(audio)
                        print("You said:", text)
                        if text  == 'good bye' or text  == 'Good bye' or text  == 'Goodbye' or text  == 'GoodBye' or text  == 'goodbye':
                               print('Finished')
                               break
                        speaking(text)
                except sr.UnknownValueError:
                        print("Sorry, I couldn't understand what you said.")
                except sr.RequestError as e:
                        print("Could not request results from Google Speech Recognition service; {0}".format(e))




                


