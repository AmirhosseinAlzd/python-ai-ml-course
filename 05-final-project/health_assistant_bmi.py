import cv2
import pyttsx3
import threading
import speech_recognition as sr

# Function to calculate BMI
def calculate_bmi(weight, height):
    return weight / (height * height)

# Function to categorize BMI
def categorize_bmi(bmi):
    if bmi > 30:
        category = "Overfat"
    elif 25 <= bmi <= 30:
        category = "Fat"
    elif 18.5 <= bmi < 25:
        category = "Normal"
    elif 17 <= bmi < 18.5:
        category = "Thin"
    else:
        category = "OverThin"
    return category

# Function to ask for input using speech
def get_input_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something:")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        return text.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't understand.")
        return None
    except sr.RequestError as e:
        print("Could not request results; {0}".format(e))
        return None

# Function to speak using pyttsx3
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# OpenCV code to capture images from the camera
def open_camera():
    camera = cv2.VideoCapture(0)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

    while True:
        cam, frame = camera.read()
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face = face_cascade.detectMultiScale(gray_frame, 1.3, 5)
        for (x, y, w, h) in face:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), thickness=4)
            gray_face = gray_frame[y:y + h, x:x + w]
            color_face = frame[y:y + h, x:x + w]
            eye = eye_cascade.detectMultiScale(gray_face, 1.3, 5)
            if len(eye) > 0:
                speak("Hello dear, how can I help you today?")
                command = get_input_speech()
                if command and "bmi" in command:
                    speak("Sure! Let's calculate your BMI.")
                    weight = float(input("Enter your weight (in kg): "))
                    height = float(input("Enter your height (in meters): "))
                    bmi = calculate_bmi(weight, height)
                    category = categorize_bmi(bmi)
                    speak(f"Your BMI is {bmi:.2f}, and you are categorized as {category}.")
                    # Rest of your code for plotting and further interaction goes here
        cv2.imshow("windowname", frame)
        if cv2.waitKey(1) & 0xff == ord("e"):
            break

    camera.release()
    cv2.destroyAllWindows()

# Function to listen for the trigger word "sophia"
def listen_for_trigger():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for 'Sophia' trigger...")
        while True:
            audio = recognizer.listen(source)
            try:
                text = recognizer.recognize_google(audio)
                if "sophia" in text.lower():
                    speak("HI, ARE YOU HUMAN?")
                    open_camera()
            except sr.UnknownValueError:
                pass

# Start listening for the trigger
listen_for_trigger()
