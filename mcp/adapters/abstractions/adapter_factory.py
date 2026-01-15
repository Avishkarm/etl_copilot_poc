class AdapterFactory:
    def __init__(self, adapters):
        self.adapters = {a.platform: a for a in adapters}

    def get_adapter(self, platform):
        return self.adapters.get(platform)
