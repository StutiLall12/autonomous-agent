from app.llm.openrouter import llm
from app.services.prompt_service import REFLECTION_PROMPT
from app.utils.logger import logger


class Reflector:

    def review(self, report):

        prompt = f"""

{REFLECTION_PROMPT}

DOCUMENT

{report}

"""

        logger.info("Reviewing report...")

        review = llm.chat(prompt)

        return review


reflector = Reflector()