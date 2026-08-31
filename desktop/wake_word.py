import speech_recognition as sr
import threading
import time
import subprocess


class WakeWordDetector:

    def __init__(self, wake_word="jarvis", event_callback=None):

        self.wake_word = wake_word.lower()
        self.event_callback = event_callback

        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        self.running = False
        self.thread = None

    def event(self, event, data=""):

        if self.event_callback:

            try:
                self.event_callback(event, data)

            except Exception as error:
                print("UI event error:", error)

    def speak(self, text):

        self.event("speaking", text)

        try:

            safe_text = text.replace("'", "''")

            command = (
                "Add-Type -AssemblyName System.Speech; "
                "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                f"$s.Speak('{safe_text}')"
            )

            subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    command
                ],
                creationflags=subprocess.CREATE_NO_WINDOW
            )

        except Exception as error:

            print("TTS error:", error)

    def start(self):

        if self.running:
            return

        self.running = True

        self.thread = threading.Thread(
            target=self._listen_loop,
            daemon=True
        )

        self.thread.start()

        print("Wake-word detector started.")

    def stop(self):

        self.running = False

        print("Wake-word detector stopped.")

    def _listen_loop(self):

        with self.microphone as source:

            print("Calibrating microphone...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            print("Ready.")

            self.event("listening")

            while self.running:

                try:

                    audio = self.recognizer.listen(
                        source,
                        timeout=3,
                        phrase_time_limit=4
                    )

                    text = (
                        self.recognizer
                        .recognize_google(audio)
                        .lower()
                        .strip()
                    )

                    print("Heard:", text)

                    if self.wake_word not in text:
                        continue

                    # Wake word detected
                    self.event("activated")

                    command = text.replace(
                        self.wake_word,
                        "",
                        1
                    ).strip()

                    command = command.replace(
                        "hey ",
                        "",
                        1
                    ).strip()

                    # --------------------------
                    # COMMAND IN SAME SENTENCE
                    # --------------------------

                    if command:

                        self.execute_command(command)

                        continue

                    # --------------------------
                    # WAKE WORD ONLY
                    # --------------------------

                    self.speak(
                        "Yes, how can I help?"
                    )

                    time.sleep(0.4)

                    self.event("listening_command")

                    command_audio = self.recognizer.listen(
                        source,
                        timeout=5,
                        phrase_time_limit=8
                    )

                    command_text = (
                        self.recognizer
                        .recognize_google(
                            command_audio
                        )
                        .lower()
                        .strip()
                    )

                    print(
                        "Command heard:",
                        command_text
                    )

                    if command_text:

                        self.execute_command(
                            command_text
                        )

                    self.event("listening")

                except sr.WaitTimeoutError:

                    continue

                except sr.UnknownValueError:

                    continue

                except sr.RequestError as error:

                    print(
                        "Speech recognition error:",
                        error
                    )

                    time.sleep(1)

                except Exception as error:

                    print(
                        "Wake-word error:",
                        error
                    )

                    time.sleep(1)

    def execute_command(self, command):

        print(
            "Executing:",
            command
        )

        self.event(
            "command",
            command
        )

        try:

            from .commands import CommandResolver

            resolver = CommandResolver()

            result = resolver.execute(command)

            message = result.get(
                "message",
                "Done."
            )

            print(
                "JARVIS:",
                message
            )

            self.event(
                "response",
                message
            )

            if result.get("success"):

                self.speak(message)

            else:

                self.speak(
                    "Sorry, " + message
                )

            # Return to listening after speaking
            self.event("listening")

        except Exception as error:

            print(
                "Command execution error:",
                error
            )

            self.event(
                "response",
                "I could not complete that command."
            )

            self.speak(
                "Sorry, I could not complete that command."
            )

            self.event("listening")