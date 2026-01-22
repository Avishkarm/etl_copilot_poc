import json
import os
from openai import AzureOpenAI
import requests
from mcp.contracts.execution_plan import ExecutionPlan
from mcp.planner.fabric_planner import get_fabric_refined_prompt


OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.1:8b"


class PlannerService:
    def __init__(self):
        self.client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_KEY", ""),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT", ""),
            api_version="2024-02-15-preview",
        )
        
    @staticmethod
    def call_ollama(prompt: str) -> str:
        response = requests.post(
            OLLAMA_URL,
            json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
            timeout=120,
        )
        response.raise_for_status()
        return response.json()["response"]

    def plan(self, prompt: str, platform: str) -> ExecutionPlan:
        refined_prompt = get_fabric_refined_prompt(prompt)
        # raw_output = self.call_ollama(refined_prompt)
        # try:
        #     llm_output = json.loads(raw_output)
        # except json.JSONDecodeError:
        #     error_response = {"error": "Invalid JSON returned by LLM", "raw_output": raw_output}
        #     print("Error Response (Beautified):")
        #     print(json.dumps(error_response, indent=4))  # Pretty print for debugging
        #     return ExecutionPlan(**error_response)  # Assuming it fits, or handle differently
        
        # response = {
        #     "intent": "create_pipeline",
        #     "platform": platform,
        #     "steps": llm_output["etl_steps"],
        #     "payload": llm_output["fabric_pipeline_payload"],
        # }
        
    
        response =  {
                "intent": "create_pipeline",
                "platform": "fabric",
                "steps": [
                    "DataIngestion",
                    "Transform",
                    "Load"
                ],
                "payload": {
                    "data_catalog": {
                        "name": "my_data_catalog"
                    },
                    "sink": {
                        "type": "delta_table"
                    }
                }
        }
        
        # Pretty print the final response for debugging/logging
        print("Final Response (Beautified):")
        print(json.dumps(response, indent=4))
        
        return ExecutionPlan(**response)
