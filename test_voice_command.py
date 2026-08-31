from desktop.wake_word import WakeWordDetector


jarvis = WakeWordDetector(
    wake_word="jarvis"
)


print()
print("==============================")
print(" JARVIS VOICE COMMAND TEST")
print("==============================")
print()
print('Say "Hey Jarvis"')
print('Then say something like:')
print('  "Open Chrome"')
print('  "Open WhatsApp"')
print('  "Open Gmail"')
print('  "Open Spotify"')
print()
print("Press Ctrl+C to stop.")
print()


jarvis.start()


try:

    while True:

        pass


except KeyboardInterrupt:

    print()
    print("Stopping JARVIS...")

    jarvis.stop()