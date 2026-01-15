class ExecutionEngine:
    def __init__(self, adapter):
        self.adapter = adapter

    def execute(self, plan, context):
        for step in plan.steps:
            if context.dry_run:
                print(f"[DRY RUN] {step.action.action_type}")
            else:
                self.adapter.execute(step.action)
                context.executed_steps.append(step.step_id)
