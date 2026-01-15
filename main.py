from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import requests
import json
from fabric_integration import create_fabric_pipeline
from mcp.contracts.mcp_envelope import McpEnvelope
from mcp.host.orchestrator import CopilotOrchestrator

app = FastAPI(title="ETL Copilot POC v3 (Ollama Offline)")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def read_root():
    return FileResponse("static/index.html")


OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.1:8b"


class ETLRequest(BaseModel):
    prompt: str
    file_metadata: dict
    execute: bool = False


orchestrator = CopilotOrchestrator()


@app.post("/copilot")
def copilot(envelope: McpEnvelope):
    return orchestrator.run(envelope)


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


def call_ollama(prompt: str) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["response"]


def mock_create_fabric_pipeline(payload: dict):
    return {
        "status": "MOCKED",
        "pipelineId": "fabric-pipeline-12345",
        "submittedPayload": payload,
    }


@app.post("/generate-etl")
def generate_etl(req: ETLRequest):
    full_prompt = f"""{SYSTEM_PROMPT}

    User Request:
    {req.prompt}

    File Metadata:
    {json.dumps(req.file_metadata)}
    """

    raw_output = call_ollama(full_prompt)

    try:
        llm_output = json.loads(raw_output)
    except json.JSONDecodeError:
        return {"error": "Invalid JSON returned by LLM", "raw_output": raw_output}

    fabric_result = None
    if req.execute:
        if req.dry_run:
            fabric_result = mock_create_fabric_pipeline(
                llm_output["fabric_pipeline_payload"]
            )
        else:
            fabric_result = create_fabric_pipeline(
                llm_output["fabric_pipeline_payload"]
            )
    return {
        "etl_steps": llm_output["etl_steps"],
        "fabric_pipeline_payload": llm_output["fabric_pipeline_payload"],
        "fabric_execution_result": fabric_result,
    }
