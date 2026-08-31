import speech_recognition as sr

recognizer = sr.Recognizer()

print("================================")
print("JARVIS MICROPHONE TEST")
print("================================")
print("Speak something after the beep...")

with sr.Microphone() as source:

    recognizer.adjust_for_ambient_noise(
        source,
        duration=1
    )

    print("Listening...")

    audio = recognizer.listen(
        source,
        timeout=10,
        phrase_time_limit=8
    )

try:

    print("Recognizing...")

    text = recognizer.recognize_google(
        audio
    )

    print()
    print("You said:")
    print(text)

except sr.WaitTimeoutError:

    print("No speech detected.")

except sr.UnknownValueError:

    print("I couldn't understand the speech.")

except sr.RequestError as error:

    print("Speech recognition service error:")
    print(error)