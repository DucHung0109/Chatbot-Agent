from typing import Optional

from pydantic import BaseModel, Field


class SupervisorDecision(BaseModel):
    """Decision made by the supervisor."""

    need_summary: bool = Field(default=False)

    need_fact_extract: bool = Field(default=False)

    need_retrieval: bool = Field(default=False)

    need_tool: bool = Field(default=False)

    tool: Optional[str] = None

    need_hint: bool = Field(default=False)

    conversation_stage: str = "conversation"

    reason: str = ""