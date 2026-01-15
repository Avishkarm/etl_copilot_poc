class ExecutionContext:
    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        self.executed_steps = []
