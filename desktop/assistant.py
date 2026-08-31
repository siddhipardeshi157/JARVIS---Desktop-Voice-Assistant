from commands import CommandProcessor
from actions import ActionEngine


class Jarvis:

    def __init__(self):

        self.name = "JARVIS"
        self.running = False

        self.command_processor = CommandProcessor()
        self.action_engine = ActionEngine()


    def start(self):

        self.running = True

        print("=" * 40)
        print("        JARVIS AI ASSISTANT")
        print("=" * 40)
        print("System: ONLINE")
        print("Status: STANDBY")
        print('Wake word: "JARVIS"')
        print("=" * 40)


        while self.running:

            command = input("\nCommand: ")

            if command.lower() in ["exit", "quit", "shutdown"]:

                self.running = False

                print("JARVIS shutting down.")

                break


            processed_command = \
                self.command_processor.process(command)

            response = \
                self.action_engine.execute(processed_command)

            print(f"JARVIS: {response}")


if __name__ == "__main__":

    jarvis = Jarvis()
    jarvis.start()