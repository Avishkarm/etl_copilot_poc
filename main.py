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


orchestrator = CopilotOrchestrator()


@app.post("/copilot")
def copilot(envelope: McpEnvelope):
    return orchestrator.run(envelope)
