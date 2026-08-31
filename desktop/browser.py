import subprocess
from urllib.parse import quote


class WebResolver:

    def __init__(self):
        pass


    # ==========================================
    # OPEN URL
    # ==========================================

    def open_url(self, url):

        try:

            subprocess.Popen(
                [
                    "cmd",
                    "/c",
                    "start",
                    "",
                    url
                ],
                shell=False
            )

            return {
                "success": True,
                "message": f"Opening {url}",
                "url": url
            }

        except Exception as error:

            return {
                "success": False,
                "message": str(error)
            }


    # ==========================================
    # OPEN WEBSITE / SEARCH
    # ==========================================

    def open_website(self, target):

        target = target.strip()

        if not target:

            return {
                "success": False,
                "message": "No website specified"
            }


        # FULL URL

        if target.startswith("http://"):
            return self.open_url(target)

        if target.startswith("https://"):
            return self.open_url(target)


        # COMMON WEB APPLICATIONS

        web_apps = {

            "gmail":
                "https://mail.google.com/",

            "youtube":
                "https://www.youtube.com/",

            "github":
                "https://github.com/",

            "instagram":
                "https://www.instagram.com/",

            "facebook":
                "https://www.facebook.com/",

            "linkedin":
                "https://www.linkedin.com/",

            "reddit":
                "https://www.reddit.com/",

            "google":
                "https://www.google.com/",

            "google maps":
                "https://maps.google.com/",

            "google drive":
                "https://drive.google.com/",

            "google docs":
                "https://docs.google.com/",

            "whatsapp web":
                "https://web.whatsapp.com/"
        }


        target_key = target.lower()


        if target_key in web_apps:

            return self.open_url(
                web_apps[target_key]
            )


        # DOMAIN

        if "." in target and " " not in target:

            return self.open_url(
                "https://" + target
            )


        # SINGLE WORD

        if " " not in target:

            return self.open_url(
                f"https://{target}.com"
            )


        # MULTI-WORD SEARCH

        query = quote(target)

        url = (
            "https://www.google.com/search?q="
            + query
        )

        return self.open_url(url)