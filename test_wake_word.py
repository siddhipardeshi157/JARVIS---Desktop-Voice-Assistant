from desktop.wake_word import WakeWordDetector


detector = WakeWordDetector()

detector.start()


print()
print('Say "JARVIS" to test the wake word.')
print("Press Ctrl+C to stop.")
print()


try:

    while True:
        pass

except KeyboardInterrupt:

    detector.stop()

    print("\nStopped.")