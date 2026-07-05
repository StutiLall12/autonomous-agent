from pydantic import BaseModel, Field


class AgentRequest(BaseModel):

    request: str = Field(
        min_length=5,
        max_length=3000
    )


class AgentResponse(BaseModel):

    plan: list[str]

    status: str

    document: str

    summary: str