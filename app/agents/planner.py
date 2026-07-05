import json
import re

from app.llm.openrouter import llm
from app.services.prompt_service import PLAN_PROMPT
from app.utils.logger import logger


class Planner:

    def create_plan(self, request: str) -> list[str]:

        prompt = PLAN_PROMPT.format(request=request)

        logger.info("Generating execution plan...")

        response = llm.chat(prompt)

        logger.info(response)

        try:
            return json.loads(response)

        except Exception:

            # Sometimes LLM wraps JSON in text.
            match = re.search(r"\[.*\]", response, re.DOTALL)

            if match:
                return json.loads(match.group())

            raise Exception("Unable to parse execution plan")


planner = Planner()