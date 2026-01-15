from pydantic import BaseModel
from typing import List
from mcp.contracts.execution_step import ExecutionStep


class ExecutionPlan(BaseModel):
    intent: str
    platform: str
    steps: List[ExecutionStep]
