from abc import ABC, abstractmethod
from mcp.contracts.adapter_capabilities import AdapterCapabilities


class PlatformAdapter(ABC):
    @property
    @abstractmethod
    def platform(self) -> str:
        pass

    @property
    @abstractmethod
    def capabilities(self) -> AdapterCapabilities:
        pass

    @abstractmethod
    def execute(self, action):
        pass
