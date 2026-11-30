from brain.command_router import CommandRouter
from brain.intent_detector import IntentDetector
from brain.conversation import Conversation
from brain.age_profiles import get_age_profile

from speech.speech_to_text import SpeechToText
from speech.text_to_speech import TextToSpeech

from utils.constants import GENERAL_QUESTION
from utils.logger import logger


class DesktopAssistant:

    def __init__(self):

        logger.info("Starting Desktop Assistant...")

        self.stt = SpeechToText()
        self.tts = TextToSpeech()

        self.intent_detector = IntentDetector()

        # Pass the single shared TextToSpeech instance into the
        # router so a second pyttsx3 engine isn't created.
        self.router = CommandRouter(tts=self.tts)

        self.conversation = Conversation()
        self.age_profile = get_age_profile("7-10")


    def set_age_group(self, age_group):

        profile = get_age_profile(age_group)

        if profile:
            self.age_profile = profile
            logger.info(f"Age profile changed to {age_group}")

        return self.age_profile

    # -------------------------------------------------

    def process_text(self, text: str):

        logger.info(f"User : {text}")

        result = self.intent_detector.detect(text)

        # ------------------------
        # AI Conversation
        # ------------------------

        if result["intent"] == GENERAL_QUESTION:

            answer = self.conversation.ask(
                result["entity"],
                self.age_profile
            )

            self.tts.speak(answer)

            return answer

        # ------------------------
        # Automation Commands
        # ------------------------

        router_response = self.router.execute(result)

        if router_response is not None:
            if router_response is False:
                return "This action is disabled. Please ask your parent or guardian."

            return str(router_response)
        
        

        intent = result["intent"]

        if intent == "OPEN_APP":
            return f"Opening {result['entity']}."

        elif intent == "CLOSE_APP":
            return f"Closing {result['entity']}."

        elif intent == "OPEN_WEBSITE":
            return f"Opening {result['entity']}."

        elif intent == "SEARCH_GOOGLE":
            return f"Searching Google for {result['entity']}."

        elif intent == "CREATE_FOLDER":
            return "Folder created successfully."

        elif intent == "CREATE_FILE":
            return "File created successfully."

        elif intent == "OPEN_FOLDER":
            return f"Opening {result['entity']}."


        elif intent in (
            "BATTERY_STATUS",
            "GET_TIME",
            "GET_DATE",
            "TAKE_SCREENSHOT"
        ):
            return "Command processed. Please check the assistant response."

        elif intent in ("LOCK_PC", "RESTART_PC", "SHUTDOWN_PC"):
            return "This action is disabled. Please ask your parent or guardian."



        elif intent == "EXIT":
            return "Goodbye."

        return "Done."

    # -------------------------------------------------

    def listen_once(self):

        text = self.stt.listen()

        if not text:

            return None, None

        print(f"\nYou : {text}")

        answer = self.process_text(text)

        return text, answer