import wave
import pyaudio

RATE = 16000
CHANNELS = 1
FORMAT = pyaudio.paInt16
SECONDS = 5

audio = pyaudio.PyAudio()

print('Recording for 5 seconds...')
print('Say: "Hey Jarvis" clearly.')

stream = audio.open(
    format=FORMAT,
    channels=CHANNELS,
    rate=RATE,
    input=True,
    frames_per_buffer=1280
)

frames = []

for _ in range(
    int(RATE / 1280 * SECONDS)
):
    frames.append(
        stream.read(
            1280,
            exception_on_overflow=False
        )
    )

stream.stop_stream()
stream.close()
audio.terminate()

with wave.open("wake_test.wav", "wb") as wf:
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(
        audio.get_sample_size(FORMAT)
        if False else 2
    )
    wf.setframerate(RATE)
    wf.writeframes(b"".join(frames))

print("Saved wake_test.wav")