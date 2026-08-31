from desktop.browser import WebResolver


browser = WebResolver()


while True:

    target = input(
        "\nEnter website/search "
        "(or type exit): "
    )


    if target.lower() == "exit":

        break


    result = browser.open_website(target)

    print(result)
