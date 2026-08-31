import time
import numpy as np
import pyaudio
import speech_recognition as sr

from openwakeword.model import Model

RATE = 16000
CHUNK = 1280

TRIGGER_SCORE = 0.12
REQUIRED_DETECTIONS = 3

# -----------------------------
# WAKE WORD MODEL
# -----------------------------

print("Loading JARVIS wake-word model...")

model = Model(
    wakeword_models=["hey_jarvis_v0.1.onnx"],
    inference_framework="onnx"
)

# -----------------------------
# SPEECH RECOGNITION
# -----------------------------

recognizer = sr.Recognizer()

# -----------------------------
# MICROPHONE
# -----------------------------

audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

print()
print('JARVIS IS RUNNING')
print('Say "Hey Jarvis" to activate.')
print()

def listen_for_command():

    print()
    print("Listening for command...")
    # Release PyAudio microphone first
    stream.stop_stream()

    try:
        with sr.Microphone() as source:

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )
            audio_data = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )
        print("Recognizing...")
        command = recognizer.recognize_google(
            audio_data
        )
        print()
        print("YOU SAID:", command)
        print()

    except sr.WaitTimeoutError:

        print("No command heard.")

    except sr.UnknownValueError:

        print("Sorry, I couldn't understand that.")

    except sr.RequestError as error:

        print("Speech recognition error:", error)

    finally:
        # Resume wake-word microphone
        stream.start_stream()

        model.reset()

        print()
        print('Back to listening for "Hey Jarvis"...')
        print()

detections = 0

try:
    while True:
        data = stream.read(
            CHUNK,
            exception_on_overflow=False
        )

        audio_data = np.frombuffer(
            data,
            dtype=np.int16
        )

        prediction = model.predict(audio_data)

        score = prediction.get(
            "hey_jarvis_v0.1.onnx",
            0.0
        )

        if score >= TRIGGER_SCORE:

            detections += 1

        else:

            detections = 0

        if detections >= REQUIRED_DETECTIONS:

            print()
            print("==============================")
            print("      JARVIS ACTIVATED")
            print("==============================")

            detections = 0

            listen_for_command()

except KeyboardInterrupt:

    print("\nStopping JARVIS...")

finally:

    stream.stop_stream()
    stream.close()
    audio.terminate()