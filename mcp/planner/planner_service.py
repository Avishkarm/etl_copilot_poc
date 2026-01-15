import os
from openai import AzureOpenAI
from mcp.contracts.execution_plan import ExecutionPlan


class PlannerService:
    def __init__(self):
        self.client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_KEY", ""),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT", ""),
            api_version="2024-02-15-preview",
        )

    def plan(self, prompt: str, platform: str) -> ExecutionPlan:
        # NOTE: simplified example
        response = {
            "intent": "create_pipeline",
            "platform": platform,
            "steps": [
                {
                    "step_id": "1",
                    "action": {
                        "action_type": "CreatePipeline",
                        "parameters": {"name": "fabric_pipeline"},
                    },
                }
            ],
        }
        return ExecutionPlan(**response)
