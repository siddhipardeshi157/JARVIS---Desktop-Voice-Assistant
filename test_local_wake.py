import numpy as np
import pyaudio

from openwakeword.model import Model

RATE = 16000
CHUNK = 1280

TRIGGER_SCORE = 0.12
REQUIRED_DETECTIONS = 3

print("Loading JARVIS wake-word model...")

model = Model(
    wakeword_models=["hey_jarvis_v0.1.onnx"],
    inference_framework="onnx"
)

print("Model loaded.")
print()
print('Listening continuously for "Hey Jarvis"...')
print("Press Ctrl+C to stop.")
print()

audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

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

        print(
            f"Wake score: {score:.3f}",
            end="\r"
        )

        if score >= TRIGGER_SCORE:

            detections += 1

        else:

            detections = 0

        if detections >= REQUIRED_DETECTIONS:

            print()
            print()
            print("==============================")
            print("       JARVIS ACTIVATED")
            print("==============================")
            print()

            detections = 0
            model.reset()


except KeyboardInterrupt:

    print("\nStopping...")


finally:

    stream.stop_stream()
    stream.close()
    audio.terminate()