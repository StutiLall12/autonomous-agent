from app.agents.reflector import reflector
from app.llm.openrouter import llm
from app.services.prompt_service import EXECUTION_PROMPT
from app.utils.logger import logger


class Executor:
    """
    Executes the AI-generated execution plan step by step.
    Each step receives the previous context so the agent
    can build upon earlier work.

    After execution, the report is reviewed by the
    reflection agent. If improvements are suggested,
    the report is regenerated once.
    """

    def execute(
        self,
        request: str,
        plan: list[str]
    ) -> str:

        context = ""

        logger.info("=" * 60)
        logger.info("Starting Plan Execution")
        logger.info("=" * 60)

        for index, task in enumerate(plan, start=1):

            logger.info(f"Executing Step {index}/{len(plan)}")
            logger.info(f"Task : {task}")

            prompt = EXECUTION_PROMPT.format(
                request=request,
                task=task,
                context=context
            )

            try:
                result = llm.chat(prompt)

            except Exception as e:

                logger.error(f"Task Failed : {task}")
                logger.error(str(e))

                raise Exception(
                    f"Execution failed while processing task: {task}"
                )

            context += f"\n\n## {task}\n{result}"

        logger.info("=" * 60)
        logger.info("Execution Completed")
        logger.info("=" * 60)

        return self._review_and_improve(context)

    def _review_and_improve(
        self,
        report: str
    ) -> str:

        logger.info("Starting Reflection Phase")

        try:

            review = reflector.review(report)

        except Exception as e:

            logger.error("Reflection Failed")
            logger.error(str(e))

            # Return original report if reflection fails
            return report

        if review.strip().upper() == "PASS":

            logger.info("Reflection Passed")

            return report

        logger.info("Reflection Suggested Improvements")

        logger.info(review)

        improve_prompt = f"""
You previously generated the following document.

Reviewer Feedback:

{review}

Current Document:

{report}

Please improve the document based on the review.

Return ONLY the improved document.
"""

        try:

            improved_report = llm.chat(improve_prompt)

            logger.info("Improved document generated.")

            return improved_report

        except Exception as e:

            logger.error("Failed to regenerate improved document.")
            logger.error(str(e))

            return report


executor = Executor()