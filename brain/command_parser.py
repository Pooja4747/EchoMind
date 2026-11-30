import re

from automation.app_registry import APPS
from utils.helpers import BASE_FILLER_WORDS
from utils.fuzzy_match import fuzzy_correct_words


class CommandParser:
    """
    Converts natural language into application names.
    """

    def __init__(self):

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
        }

        self.ignore_words = BASE_FILLER_WORDS | {
            "to",
            "for",
            "open",
            "launch",
            "start",
            "run",
            "use",
            "show",
            "opening",
            "app",
            "application",
        }

        # Vocabulary of individual words used for fuzzy correction.
        # Built from every app name, every alias, and every extra
        # alias, split into single words (so multi-word phrases
        # like "command prompt" still get corrected word-by-word).
        self.vocabulary = self._build_vocabulary()

    def _build_vocabulary(self):

        vocab = set()

        for app, details in APPS.items():

            for word in app.split():
                vocab.add(word)

            for alias in details["aliases"]:

                for word in alias.split():
                    vocab.add(word)

        for alias, app in self.extra_aliases.items():

            for word in alias.split():
                vocab.add(word)

            for word in app.split():
                vocab.add(word)

        return vocab

    def clean_text(self, text: str) -> str:
        """
        Removes punctuation and unnecessary words.
        """

        text = text.lower()

        text = re.sub(r"[^\w\s]", "", text)

        words = []

        for word in text.split():

            if word not in self.ignore_words:
                words.append(word)

        return " ".join(words)




    def parse(self, text: str, apply_fuzzy=True):
        """
        Returns the canonical application name.
        Exact matching is always attempted first.
        Fuzzy matching is optional.
        """

        cleaned = self.clean_text(text)

        # Attempt 1: Exact matching
        matched = self._match_in_text(cleaned)

        if matched:
            return matched

        # Skip fuzzy correction if text is already corrected
        if not apply_fuzzy:
            return None

        # Attempt 2: Fuzzy matching
        words = cleaned.split()

        corrected_words = fuzzy_correct_words(
            words,
            self.vocabulary,
            threshold=75
        )

        corrected_text = " ".join(corrected_words)

        return self._match_in_text(corrected_text)




    def _match_in_text(self, text):

        for app, details in APPS.items():

            if app in text:
                return app

            for alias in details["aliases"]:

                if alias in text:
                    return app

        for alias, app in self.extra_aliases.items():

            if alias in text:
                return app

        return None