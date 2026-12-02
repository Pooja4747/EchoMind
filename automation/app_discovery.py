
import os
import json
import subprocess
from pathlib import Path

from utils.logger import logger


class AppDiscovery:

    def __init__(self):

        self.app_paths = {}

        self.start_menu_paths = [
            Path(os.environ.get("APPDATA", "")) /
            "Microsoft/Windows/Start Menu/Programs",

            Path(os.environ.get("PROGRAMDATA", "")) /
            "Microsoft/Windows/Start Menu/Programs"
        ]

        self.discover_apps()

    def discover_apps(self):

        self.app_paths.clear()

        # Discover traditional Start Menu shortcuts
        for folder in self.start_menu_paths:

            if not folder.exists():
                continue

            for shortcut in folder.rglob("*.lnk"):

                app_name = shortcut.stem.lower().strip()

                if app_name:
                    self.app_paths[app_name] = str(shortcut)

        # Discover Windows registered applications
        try:

            command = (
                "Get-StartApps | "
                "Select-Object Name, AppID | "
                "ConvertTo-Json -Compress"
            )

            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    command
                ],
                capture_output=True,
                text=True,
                timeout=20
            )

            if result.returncode == 0 and result.stdout.strip():

                apps = json.loads(result.stdout)

                # Convert single result into a list
                if isinstance(apps, dict):
                    apps = [apps]

                for app in apps:

                    name = str(app.get("Name", "")).lower().strip()
                    app_id = str(app.get("AppID", "")).strip()

                    if name and app_id:

                        # Preserve an existing Start Menu shortcut
                        self.app_paths.setdefault(
                            name,
                            f"shell:AppsFolder\\{app_id}"
                        )

        except Exception as e:

            logger.error(
                f"Windows application discovery failed: {e}"
            )

        logger.info(
            f"Discovered {len(self.app_paths)} applications."
        )

        return self.app_paths

    def find_app(self, app_name):

        app_name = app_name.lower().strip()

        if app_name in self.app_paths:
            return self.app_paths[app_name]

        matches = [
            (name, path)
            for name, path in self.app_paths.items()
            if app_name in name
        ]

        if len(matches) == 1:
            return matches[0][1]

        return None
