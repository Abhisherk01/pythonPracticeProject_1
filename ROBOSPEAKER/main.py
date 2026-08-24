import pyttsx3

engine = pyttsx3.init("sapi5")

print("Welcome to RoboSpeaker 1.1 Created by Abhishek -_-")

while True:
    text = input("Enter what you want me to speak (type 'q' to exit): ")

    if text.lower() == "q":
        print("Goodbye!")
        break

    engine.say(text)
    engine.runAndWait()