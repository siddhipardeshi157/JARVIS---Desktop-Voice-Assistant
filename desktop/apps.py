import os
import subprocess
from pathlib import Path
from difflib import get_close_matches


class AppResolver:

    def __init__(self):

        self.app_paths = {}
        self.windows_apps = {}

        self.scan_installed_apps()
        self.scan_start_menu_apps()
        self.scan_windows_apps()


    # ==========================================
    # NORMAL .EXE APPLICATIONS
    # ==========================================

    def scan_installed_apps(self):

        print("Scanning installed applications...")

        search_locations = [

            Path(
                os.environ.get(
                    "ProgramFiles",
                    r"C:\Program Files"
                )
            ),

            Path(
                os.environ.get(
                    "ProgramFiles(x86)",
                    r"C:\Program Files (x86)"
                )
            ),

            Path(
                os.environ.get(
                    "LOCALAPPDATA",
                    ""
                )
            ) / "Programs",

        ]


        for location in search_locations:

            if not location.exists():
                continue

            try:

                for file in location.rglob("*.exe"):

                    app_name = file.stem.lower()

                    if any(
                        word in app_name
                        for word in [
                            "uninstall",
                            "unins",
                            "update",
                            "updater",
                            "crash",
                            "helper",
                            "setup",
                            "installer"
                        ]
                    ):
                        continue

                    if app_name not in self.app_paths:

                        self.app_paths[app_name] = str(file)

            except (
                PermissionError,
                OSError
            ):
                continue


        print(
            f"Found {len(self.app_paths)} "
            "executable applications."
        )


    # ==========================================
    # START MENU APPLICATIONS
    # ==========================================

    def scan_start_menu_apps(self):

        print("Scanning Start Menu applications...")

        locations = [

            Path(
                os.environ.get("APPDATA", "")
            ) / r"Microsoft\Windows\Start Menu\Programs",

            Path(
                os.environ.get("PROGRAMDATA", "")
            ) / r"Microsoft\Windows\Start Menu\Programs"

        ]


        for location in locations:

            if not location.exists():
                continue

            try:

                for shortcut in location.rglob("*.lnk"):

                    app_name = shortcut.stem.lower()

                    if any(
                        word in app_name
                        for word in [
                            "uninstall",
                            "documentation",
                            "website",
                            "help"
                        ]
                    ):
                        continue

                    if app_name not in self.app_paths:

                        self.app_paths[app_name] = str(
                            shortcut
                        )

            except (
                PermissionError,
                OSError
            ):
                continue


        print(
            f"Total desktop applications: "
            f"{len(self.app_paths)}"
        )


    # ==========================================
    # WINDOWS REGISTERED / STORE APPS
    # ==========================================

    def scan_windows_apps(self):

        print(
            "Scanning Windows registered applications..."
        )

        try:

            command = [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-StartApps | "
                "ForEach-Object { "
                "$_.Name + '|' + $_.AppID "
                "}"
            ]

            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="ignore"
            )


            for line in result.stdout.splitlines():

                if "|" not in line:
                    continue

                name, app_id = line.split(
                    "|",
                    1
                )

                name = name.strip()
                app_id = app_id.strip()

                if not name or not app_id:
                    continue

                self.windows_apps[
                    name.lower()
                ] = app_id


            print(
                f"Found {len(self.windows_apps)} "
                "Windows registered applications."
            )


        except Exception as error:

            print(
                "Windows app scan failed:",
                error
            )


    # ==========================================
    # FIND APPLICATION
    # ==========================================

    def find_app(self, target):

        target = target.lower().strip()


        # Exact desktop match
        if target in self.app_paths:

            return (
                "desktop",
                target,
                self.app_paths[target]
            )


        # Exact Windows app match
        if target in self.windows_apps:

            return (
                "windows",
                target,
                self.windows_apps[target]
            )


        # Close desktop match
        matches = get_close_matches(
            target,
            self.app_paths.keys(),
            n=1,
            cutoff=0.75
        )

        if matches:

            name = matches[0]

            return (
                "desktop",
                name,
                self.app_paths[name]
            )


        # Close Windows app match
        matches = get_close_matches(
            target,
            self.windows_apps.keys(),
            n=1,
            cutoff=0.75
        )

        if matches:

            name = matches[0]

            return (
                "windows",
                name,
                self.windows_apps[name]
            )


        # Word-based matching
        target_words = set(
            target.split()
        )

        best_match = None
        best_score = 0


        for app_name in (
            list(self.app_paths.keys()) +
            list(self.windows_apps.keys())
        ):

            score = len(
                target_words &
                set(app_name.split())
            )

            if score > best_score:

                best_score = score
                best_match = app_name


        if best_match and best_score > 0:

            if best_match in self.app_paths:

                return (
                    "desktop",
                    best_match,
                    self.app_paths[best_match]
                )

            return (
                "windows",
                best_match,
                self.windows_apps[best_match]
            )


        return None


    # ==========================================
    # OPEN APPLICATION
    # ==========================================

    def open_app(self, target):

        result = self.find_app(target)

        if not result:

            return {
                "success": False,
                "message":
                    f"Application '{target}' not found"
            }


        app_type, app_name, app_path = result


        try:

            if app_type == "desktop":

                if app_path.lower().endswith(
                    ".lnk"
                ):

                    os.startfile(app_path)

                else:

                    subprocess.Popen(
                        [app_path],
                        shell=False
                    )


            elif app_type == "windows":

                subprocess.Popen(
                    [
                        "explorer.exe",
                        f"shell:AppsFolder\\{app_path}"
                    ],
                    shell=False
                )


            return {

                "success": True,

                "message":
                    f"Opening {app_name}",

                "type":
                    app_type,

                "path":
                    app_path

            }


        except Exception as error:

            return {

                "success": False,

                "message":
                    str(error)

            }


    # ==========================================
    # CLOSE APPLICATION
    # ==========================================

    def close_app(self, target):

        result = self.find_app(target)

        if not result:

            return {
                "success": False,
                "message":
                    f"Application '{target}' not found"
            }


        app_type, app_name, app_path = result


        # Get executable/process name.
        if app_type == "desktop":

            if app_path.lower().endswith(".exe"):

                process_name = (
                    Path(app_path).name
                )

            else:

                # For shortcuts we use the app name.
                process_name = (
                    app_name + ".exe"
                )

        else:

            # Store apps don't always have a predictable
            # executable name, so use a PowerShell search.
            process_name = None


        try:

            # ======================================
            # NORMAL DESKTOP APPLICATION
            # ======================================

            if process_name:

                result = subprocess.run(
                    [
                        "taskkill",
                        "/F",
                        "/IM",
                        process_name
                    ],
                    capture_output=True,
                    text=True
                )


                if result.returncode == 0:

                    return {
                        "success": True,
                        "message":
                            f"Closed {app_name}"
                    }


                return {
                    "success": False,
                    "message":
                        f"{app_name} is not running"
                }


            # ======================================
            # WINDOWS / STORE APPLICATION
            # ======================================

            command = (
                "Get-Process | "
                f"Where-Object {{$_.ProcessName -like '*{app_name}*'}} | "
                "Stop-Process -Force"
            )


            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    command
                ],
                capture_output=True,
                text=True
            )


            if result.returncode == 0:

                return {
                    "success": True,
                    "message":
                        f"Closed {app_name}"
                }


            return {
                "success": False,
                "message":
                    f"Could not close {app_name}"
            }


        except Exception as error:

            return {

                "success": False,

                "message":
                    str(error)

            }