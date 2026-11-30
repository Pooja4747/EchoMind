
from models.llm import llm
from brain.prompt import SYSTEM_PROMPT
from utils.logger import logger


class Conversation:
    """
    Handles age-adaptive AI conversations.
    """

    def __init__(self):
        logger.info("Conversation module initialized.")

    def ask(self, question: str, age_profile=None) -> str:

        logger.info("Question received.")

        if age_profile is None:
            age_profile = {
                "name": "Young Learner",
                "age_group": "7-10",
                "response_style": "Use simple language and friendly examples."
            }

        age_group = age_profile.get("age_group", "7-10")
        response_style = age_profile.get(
            "response_style",
            "Use simple language."
        )

        age_instructions = f"""
You are EchoMind, a friendly and helpful AI assistant for children.

Selected age group: {age_group}

Response style:
{response_style}

Important guidelines:
1. Adapt your language to the selected age group.
2. Be friendly, patient and respectful.
3. Explain difficult concepts using suitable examples.
4. Never make fun of spelling or pronunciation mistakes.
5. Do not ask children for personal or private information.
6. If you are unsure, honestly say so.
7. Never encourage dangerous activities.
8. Keep answers appropriate for children.
"""

        prompt = f"""
{SYSTEM_PROMPT}

{age_instructions}

User: {question}

EchoMind:
"""

        response = llm.invoke(prompt)

        answer = response.content.strip()

        logger.info("Age-adaptive response generated.")

        return answer
