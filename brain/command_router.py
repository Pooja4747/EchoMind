from automation.app_controller import AppController
from automation.browser_controller import BrowserController
from automation.file_controller import FileController
from automation.system_controller import SystemController

from brain.conversation import Conversation

from speech.text_to_speech import TextToSpeech

from utils.constants import (
    OPEN_APP,
    CLOSE_APP,
    OPEN_WEBSITE,
    OPEN_FOLDER,
    SEARCH_GOOGLE,
    CREATE_FOLDER,
    CREATE_FILE,
    SHUTDOWN_PC,
    RESTART_PC,
    LOCK_PC,
    TAKE_SCREENSHOT,
    BATTERY_STATUS,
    GET_TIME,
    GET_DATE,
    EXIT,
    GENERAL_QUESTION,
)


class CommandRouter:

    def __init__(self, tts=None):

        # Reuse a shared TextToSpeech engine if one is passed in,
        # instead of creating a second pyttsx3 instance.
        self.tts = tts or TextToSpeech()

        self.app_controller = AppController()
        self.browser_controller = BrowserController()
        self.file_controller = FileController()
        self.system_controller = SystemController()

        self.conversation = Conversation()

    def execute(self, result):

        intent = result["intent"]
        entity = result["entity"]

        # ----------------------------
        # OPEN APPLICATION
        # ----------------------------

        if intent == OPEN_APP:

            success = self.app_controller.open_app(entity)

            if success:
                message = f"Opening {entity}."
            else:
                message = "Sorry, I couldn't open that application."

            self.tts.speak(message)
            return message

        # ----------------------------
        # CLOSE APPLICATION
        # ----------------------------

        elif intent == CLOSE_APP:

            success = self.app_controller.close_app(entity)

            if success:
                message = f"Closing {entity}."
            else:
                message = "Unable to close the application."

            self.tts.speak(message)
            return message


        # ----------------------------
        # OPEN WEBSITE
        # ----------------------------


        elif intent == OPEN_WEBSITE:

            success = self.browser_controller.open_website(entity)

            if success:
                message = f"Opening {entity}."
            else:
                message = "Sorry, I couldn't open that website."

            self.tts.speak(message)
            return message

        # ----------------------------
        # GOOGLE SEARCH
        # ---------------------------

        elif intent == SEARCH_GOOGLE:

            success = self.browser_controller.google_search(entity)

            if success:
                message = f"Searching Google for {entity}."
            else:
                message = "Unable to search Google."

            self.tts.speak(message)
            return message


        # ----------------------------
        # OPEN FOLDER
        # ----------------------------

        elif intent == OPEN_FOLDER:

            success = self.file_controller.open_known_folder(entity)

            if success:
                message = f"Opening {entity}."
            else:
                message = "Unable to open the folder."

            self.tts.speak(message)
            return message

        # ----------------------------
        # CREATE FOLDER
        # ----------------------------

        elif intent == CREATE_FOLDER:

            path = self.file_controller.create_folder(entity)

            if path:
                message = f"📁 Folder created successfully!\n\nLocation: `{path}`"
                self.tts.speak("Folder created successfully.")
            else:
                message = "Unable to create the folder."
                self.tts.speak(message)

            return message
        

        # ----------------------------
        # CREATE FILE
        # ----------------------------

        elif intent == CREATE_FILE:

            path = self.file_controller.create_file(entity)

            if path:
                message = f"📄 File created successfully!\n\nLocation: `{path}`"
                self.tts.speak("File created successfully.")
            else:
                message = "Unable to create the file."
                self.tts.speak(message)

            return message





        elif intent == SHUTDOWN_PC:

            self.tts.speak(
                "This action is disabled. Please ask your parent or guardian."
            )
            return "This action is disabled. Please ask your parent or guardian."

        elif intent == RESTART_PC:

            self.tts.speak(
                "This action is disabled. Please ask your parent or guardian.")
            return "This action is disabled. Please ask your parent or guardian."

        elif intent == LOCK_PC:

            self.tts.speak(
                "This action is disabled. Please ask your parent or guardian."
            )
            return "This action is disabled. Please ask your parent or guardian."



        # ----------------------------
        # TAKE SCREENSHOT
        # ----------------------------

        elif intent == TAKE_SCREENSHOT:

            path = self.system_controller.take_screenshot()

            if path:
                message = f"Screenshot captured successfully. Saved at: {path}"
            else:
                message = "Unable to capture screenshot."

            self.tts.speak(
                "Screenshot captured successfully."
                if path else message
            )

            return message

        # ----------------------------
        # BATTERY STATUS
        # ----------------------------

        elif intent == BATTERY_STATUS:
            message = self.system_controller.battery_status()

            print(f"\nAssistant : {message}")
            self.tts.speak(message)

            return message


        # ----------------------------
        # CURRENT TIME
        # ----------------------------

        elif intent == GET_TIME:

            message = self.system_controller.current_time()

            print(f"\nAssistant : {message}")
            self.tts.speak(message)

            return message

        # ----------------------------
        # CURRENT DATE
        # ----------------------------

        elif intent == GET_DATE:

            message = self.system_controller.current_date()

            print(f"\nAssistant : {message}")
            self.tts.speak(message)

            return message

        # ----------------------------
        # EXIT
        # ----------------------------

        elif intent == EXIT:

            self.tts.speak("Goodbye.")

            raise SystemExit

        # ----------------------------
        # AI CONVERSATION
        # ----------------------------

        elif intent == GENERAL_QUESTION:

            answer = self.conversation.ask(entity)

            print(f"\nAssistant : {answer}")

            self.tts.speak(answer)

            return answer