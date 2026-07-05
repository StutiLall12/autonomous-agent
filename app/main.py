from fastapi import FastAPI
from fastapi import HTTPException

from app.models import AgentRequest
from app.models import AgentResponse

from app.agents.planner import planner
from app.agents.executor import executor

from app.services.document_service import document_service

from app.utils.logger import logger

app = FastAPI(
    title="Autonomous AI Agent",
    version="1.0"
)


@app.get("/")
def home():

    return {
        "message": "Autonomous AI Agent Running"
    }


@app.post(
    "/agent",
    response_model=AgentResponse
)
def run_agent(
    request: AgentRequest
):

    try:

        logger.info("=" * 60)

        logger.info("New Request")

        logger.info(request.request)

        logger.info("=" * 60)

        plan = planner.create_plan(
            request.request
        )

        report = executor.execute(

            request=request.request,

            plan=plan

        )

        document = document_service.generate_doc(

            request=request.request,

            report=report

        )

        return AgentResponse(

            plan=plan,

            status="Completed",

            document=document,

            summary="Document generated successfully."

        )

    except Exception as e:

        logger.exception(e)

        raise HTTPException(

            status_code=500,

            detail=str(e)

        )