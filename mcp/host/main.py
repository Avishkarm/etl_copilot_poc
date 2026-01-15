from fastapi import FastAPI
from mcp_contracts.mcp_envelope import McpEnvelope
from mcp_host.orchestrator import CopilotOrchestrator

app = FastAPI()
orchestrator = CopilotOrchestrator()


@app.post("/copilot")
def copilot(envelope: McpEnvelope):
    return orchestrator.run(envelope)
