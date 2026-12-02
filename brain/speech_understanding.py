import re

from utils.logger import logger
from utils.fuzzy_match import fuzzy_correct_words
from rapidfuzz import process, fuzz

class SpeechUnderstanding:

    def __init__(self):
        logger.info("Speech Understanding module initialized.")

    def normalize_text(self, text):
        if not text:
            return ""

        text = text.lower().strip()
        text = re.sub(r"[^\w\s]", "", text)
        text = re.sub(r"\s+", " ", text)

        logger.info("Speech text normalized.")

        return text

    def find_similar_command(self, text, vocabulary, threshold=80):
        if not text:
            return text

        words = text.split()

        corrected_words = fuzzy_correct_words(
            words,
            vocabulary,
            threshold=threshold
        )

        corrected_text = " ".join(corrected_words)

        logger.info(
            f"Command matching completed: {corrected_text}"
        )

        return corrected_text


    def analyze_corrections(self, original_text, corrected_text):
        """
        Identify words changed during speech correction.
        """

        original_words = original_text.split()
        corrected_words = corrected_text.split()

        corrections = []

        for original, corrected in zip(
            original_words,
            corrected_words
        ):
            if original != corrected:
                corrections.append({
                    "original": original,
                    "corrected": corrected
                })

        return {
            "corrections": corrections,
            "correction_made": len(corrections) > 0
        }
    

    def understand_speech(self, text, vocabulary):
        normalized_text = self.normalize_text(text)

        corrected_text = self.find_similar_command(
            normalized_text,
            vocabulary
        )       
        
        correction_details = self.analyze_corrections(
            normalized_text,
            corrected_text
        )


        return {
            "original_text": text,
            "normalized_text": normalized_text,
            "corrected_text": corrected_text,
            "corrections": correction_details["corrections"],
            "correction_made": correction_details["correction_made"]
        }

    