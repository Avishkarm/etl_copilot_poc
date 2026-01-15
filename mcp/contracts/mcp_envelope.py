from pydantic import BaseModel
from typing import Dict, Any


class McpEnvelope(BaseModel):
    prompt: str
    platform: str
    dry_run: bool = False
    metadata: Dict[str, Any] = {}
