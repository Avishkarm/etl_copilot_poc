class MCPCommandRouter:
    def route(self, command: str, payload: dict):
        if command == "create_etl_pipeline":
            return {
                "tool": "fabric_pipeline_generator",
                "payload": payload
            }
        raise ValueError("Unknown MCP command")
