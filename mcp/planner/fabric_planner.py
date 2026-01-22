import json


SYSTEM_PROMPT = """You are an ETL Copilot for Microsoft Fabric.

You MUST return ONLY valid JSON with the structure:
{
  "etl_steps": ["step1", "step2"],
  "fabric_pipeline_payload": {}
}

Rules:
- No explanation text
- No markdown
- Only JSON
- Use Fabric Lakehouse concepts
"""


def get_fabric_refined_prompt(prompt: str) -> str:
    full_prompt = f"""{SYSTEM_PROMPT}

    User Request:
    {prompt}
    """
    return full_prompt
