from mcp.adapters.abstractions.platform_adapter import PlatformAdapter
from mcp.contracts.adapter_capabilities import AdapterCapabilities


class FabricAdapter(PlatformAdapter):
    @property
    def platform(self):
        return "fabric"

    @property
    def capabilities(self):
        return AdapterCapabilities({"CreatePipeline"})

    def execute(self, action):
        print(f"[FABRIC] Executing {action.action_type}")
