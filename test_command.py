from desktop.commands import CommandResolver


jarvis = CommandResolver()


print("\nJARVIS command system ready.")
print("Try commands like:")
print("  open chrome")
print("  open whatsapp")
print("  open spotify")
print("  open gmail")
print("  open github")
print("  search Python decorators")
print("Type exit to stop.\n")


while True:

    command = input(
        "JARVIS > "
    )


    if command.lower().strip() == "exit":

        break


    result = jarvis.execute(
        command
    )


    print(
        "RESULT:",
        result
    )