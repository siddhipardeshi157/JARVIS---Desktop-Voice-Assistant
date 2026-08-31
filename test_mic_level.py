import pyaudio
import numpy as np

RATE = 16000
CHUNK = 1280

audio = pyaudio.PyAudio()

print("Available microphones:")
for i in range(audio.get_device_count()):
    info = audio.get_device_info_by_index(i)

    if info["maxInputChannels"] > 0:
        print(
            i,
            "-",
            info["name"]
        )

print()
print("Opening default microphone...")
print("Speak loudly for a few seconds.")
print("Press Ctrl+C to stop.")
print()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=RATE,
    input=True,
    frames_per_buffer=CHUNK
)

try:

    while True:

        data = stream.read(
            CHUNK,
            exception_on_overflow=False
        )

        samples = np.frombuffer(
            data,
            dtype=np.int16
        )

        level = np.abs(samples).mean()

        print(
            f"Microphone level: {level:.0f}",
            end="\r"
        )

except KeyboardInterrupt:

    print("\nStopped.")

finally:

    stream.stop_stream()
    stream.close()
    audio.terminate()