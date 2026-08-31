from desktop.commands import CommandParser


parser = CommandParser()


tests = [
    "Open YouTube",
    "Open Instagram",
    "Search Python tutorials",
    "Search for best places in Pune",
    "Hello Jarvis"
]


for command in tests:

    result = parser.parse(command)

    print()
    print("COMMAND:", command)
    print("RESULT:", result)
