from desktop.apps import AppResolver


apps = AppResolver()


while True:

    target = input(
        "\nEnter an application name "
        "(or type exit): "
    )


    if target.lower() == "exit":

        break


    result = apps.open_app(target)

    print(result)
