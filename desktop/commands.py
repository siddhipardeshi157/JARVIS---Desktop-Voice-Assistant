from .apps import AppResolver
from .browser import WebResolver
from urllib.parse import quote
import subprocess


class CommandResolver:

    def __init__(self):
        print("Initializing command resolver...")

        self.apps = AppResolver()
        self.browser = WebResolver()

        self.web_destinations = {
            "gmail",
            "youtube",
            "github",
            "instagram",
            "facebook",
            "linkedin",
            "reddit",
            "google",
            "google maps",
            "google drive",
            "google docs",
            "whatsapp web",
        }

        # Common application names → Windows process names
        self.process_names = {
            "chrome": "chrome.exe",
            "google chrome": "chrome.exe",
            "edge": "msedge.exe",
            "microsoft edge": "msedge.exe",
            "firefox": "firefox.exe",
            "notepad": "notepad.exe",
            "calculator": "CalculatorApp.exe",
            "calc": "CalculatorApp.exe",
            "spotify": "Spotify.exe",
            "discord": "Discord.exe",
            "vlc": "vlc.exe",
            "word": "WINWORD.EXE",
            "microsoft word": "WINWORD.EXE",
            "excel": "EXCEL.EXE",
            "microsoft excel": "EXCEL.EXE",
            "powerpoint": "POWERPNT.EXE",
            "microsoft powerpoint": "POWERPNT.EXE",
            "visual studio code": "Code.exe",
            "vs code": "Code.exe",
            "code": "Code.exe",
        }

        print("Command resolver ready.")

    def is_web_destination(self, target):
        return target.lower().strip() in self.web_destinations

    def play_music(self, song):
        song = song.strip()

        if not song:
            return {
                "success": False,
                "message": "Please tell me what song to play."
            }

        url = (
            "https://www.youtube.com/results?search_query="
            + quote(song)
        )

        return self.browser.open_url(url)

    def open_target(self, target):
        target = target.strip()

        if not target:
            return {
                "success": False,
                "message": "Nothing to open."
            }

        if self.is_web_destination(target):
            return self.browser.open_website(target)

        result = self.apps.open_app(target)

        if result["success"]:
            return result

        return self.browser.open_website(target)

    def close_target(self, target):
        target = target.lower().strip()

        if not target:
            return {
                "success": False,
                "message": "Please tell me what to close."
            }

        process_name = self.process_names.get(target)

        if not process_name:
            return {
                "success": False,
                "message": f"I don't know how to close {target}."
            }

        try:
            result = subprocess.run(
                [
                    "taskkill",
                    "/IM",
                    process_name,
                    "/F"
                ],
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                return {
                    "success": True,
                    "message": f"{target} has been closed."
                }

            return {
                "success": False,
                "message": f"{target} is not currently running."
            }

        except Exception as error:
            print("Close application error:", error)

            return {
                "success": False,
                "message": f"I could not close {target}."
            }

    def execute(self, command):

        command = command.strip()

        if not command:
            return {
                "success": False,
                "message": "Empty command."
            }

        words = command.split()
        action = words[0].lower()

        # PLAY MUSIC
        if action == "play":
            song = command[len(words[0]):].strip()
            return self.play_music(song)

        # OPEN
        if action == "open":
            target = command[len(words[0]):].strip()
            return self.open_target(target)

        # CLOSE
        if action in ["close", "exit", "quit"]:
            target = command[len(words[0]):].strip()
            return self.close_target(target)

        # SEARCH
        if action in ["search", "google", "find"]:

            query = command[len(words[0]):].strip()

            if not query:
                return {
                    "success": False,
                    "message": "Nothing to search."
                }

            return self.browser.open_website(query)

        return {
            "success": False,
            "message": f"I don't know how to execute: {command}"
        }