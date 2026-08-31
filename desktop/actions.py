from datetime import datetime


class ActionEngine:

    def execute(self, command):

        command_type = command.get("type")

        if command_type == "time":
            return self.get_time()

        if command_type == "date":
            return self.get_date()

        if command_type == "open":
            return self.open_target(command["target"])

        if command_type == "calculate":
            return self.calculate(command["expression"])

        return "I don't know how to perform that action yet."

    def get_time(self):

        current_time = datetime.now().strftime("%I:%M %p")

        return f"The current time is {current_time}."

    def get_date(self):

        current_date = datetime.now().strftime(
            "%A, %d %B %Y"
        )

        return f"Today is {current_date}."

    def open_target(self, target):

        return f"I will open {target}."

    def calculate(self, expression):

        return f"I received the calculation: {expression}."