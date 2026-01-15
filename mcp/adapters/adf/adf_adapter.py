from mcp.adapters.abstractions.platform_adapter import PlatformAdapter
from mcp.contracts.adapter_capabilities import AdapterCapabilities


class ADFAdapter(PlatformAdapter):
    @property
    def platform(self):
        return "adf"

    @property
    def capabilities(self):
        return AdapterCapabilities({"CreatePipeline", "DeletePipeline"})

    def execute(self, action):
        print(f"[ADF] Executing {action.action_type}")
