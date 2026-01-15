from typing import Set


class AdapterCapabilities:
    def __init__(self, supported_actions: Set[str]):
        self.supported_actions = supported_actions
