
import re

from automation.app_registry import APPS
from automation.app_discovery import AppDiscovery
from utils.helpers import BASE_FILLER_WORDS
from utils.fuzzy_match import fuzzy_correct_words


class CommandParser:
    """
    Converts natural language into application names,
    including dynamically discovered Windows applications.
    """

    def __init__(self):

        self.app_discovery = AppDiscovery()

        self.extra_aliases = {
            "draw": "paint",
            "drawing": "paint",
            "painting": "paint",
            "write": "notepad",
            "notes": "notepad",
            "math": "calculator",
            "maths": "calculator",
            "calculate": "calculator",
            "terminal": "command prompt",
            "cmd": "command prompt",
            "explorer": "explorer",
            "files": "explorer",
            "powershell": "powershell",
            "power shell": "powershell",
            "chrome": "google chrome",
        }

        self.ignore_words = BASE_FILLER_WORDS | {
            "to", "for", "open", "launch", "start", "run",
            "use", "show", "opening", "app", "application"
        }

        self.vocabulary = self._build_vocabulary()

    def _build_vocabulary(self):

        vocab = set()

        for app, details in APPS.items():

            vocab.update(app.split())

            for alias in details["aliases"]:
                vocab.update(alias.split())

        for alias, app in self.extra_aliases.items():
            vocab.update(alias.split())
            vocab.update(app.split())

        # Add dynamically discovered application names
        for app_name in self.app_discovery.app_paths:
            vocab.update(app_name.split())

        return vocab

    def clean_text(self, text):

        text = text.lower()
        text = re.sub(r"[^\w\s]", "", text)

        words = [
            word for word in text.split()
            if word not in self.ignore_words
        ]

        return " ".join(words)

    def parse(self, text: str, apply_fuzzy=True):

        cleaned = self.clean_text(text)

        matched = self._match_in_text(cleaned)

        if matched:
            return matched

        if not apply_fuzzy:
            return None

        words = cleaned.split()

        corrected_words = fuzzy_correct_words(
            words,
            self.vocabulary,
            threshold=75
        )

        corrected_text = " ".join(corrected_words)

        return self._match_in_text(corrected_text)

    def _match_in_text(self, text):

        # Existing registered applications
        for app, details in APPS.items():

            if re.search(r"\b" + re.escape(app) + r"\b", text):
                return app

            for alias in details["aliases"]:

                if re.search(r"\b" + re.escape(alias) + r"\b", text):
                    return app

        # Existing extra aliases
        for alias, app in self.extra_aliases.items():

            if re.search(r"\b" + re.escape(alias) + r"\b", text):
                return app

        # Dynamically discovered applications
        discovered_names = sorted(
            self.app_discovery.app_paths.keys(),
            key=len,
            reverse=True
        )

        for app_name in discovered_names:

            if re.search(
                r"\b" + re.escape(app_name) + r"\b",
                text
            ):
                return app_name

        return None
