
import os
import subprocess

from automation.app_registry import APPS
from automation.app_discovery import AppDiscovery
from utils.logger import logger


class AppController:

    def __init__(self):

        self.app_discovery = AppDiscovery()

        logger.info("App Controller initialized.")

    def find_application(self, app_name):

        app_name = app_name.lower().strip()

        # First check registered applications
        for app, details in APPS.items():

            if app == app_name or app_name in details["aliases"]:
                return {
                    "type": "registered",
                    "details": details
                }

        # Then check dynamically discovered applications
        app_path = self.app_discovery.find_app(app_name)

        if app_path:
            return {
                "type": "discovered",
                "path": app_path
            }

        return None

    def open_app(self, app_name):

        app = self.find_application(app_name)

        if app is None:
            logger.warning(f"Application not found: {app_name}")
            return False

        try:

            if app["type"] == "registered":

                command = app["details"]["command"]

                if command.lower().startswith("ms-"):
                    os.startfile(command)

                else:
                    subprocess.Popen(command)

            else:
                # Launch Windows registered apps
                if app["path"].startswith("shell:AppsFolder\\"):
                    subprocess.Popen(
                        ["explorer.exe", app["path"]]
                    )
                else:
                    os.startfile(app["path"])

            
            logger.info(f"Opened application: {app_name}")
            return True

        except Exception as e:

            logger.error(f"Unable to open {app_name}: {e}")
            return False

    def close_app(self, app_name):

        app = self.find_application(app_name)

        if app is None or app["type"] != "registered":
            return False

        try:

            command = app["details"]["command"]

            if not command.lower().endswith(".exe"):
                return False

            exe = os.path.basename(command)

            result = subprocess.run(
                ["taskkill", "/IM", exe, "/F"],
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                logger.info(f"Closed application: {app_name}")
                return True

            return False

        except Exception as e:

            logger.error(f"Unable to close {app_name}: {e}")
            return False
