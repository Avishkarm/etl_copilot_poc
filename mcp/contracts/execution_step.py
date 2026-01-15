from pydantic import BaseModel
from mcp.contracts.abstract_action import AbstractAction


class ExecutionStep(BaseModel):
    step_id: str
    action: AbstractAction
