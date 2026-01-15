class CapabilityValidator:
    def validate(self, plan, capabilities):
        for step in plan.steps:
            if step.action.action_type not in capabilities.supported_actions:
                raise ValueError(f"Unsupported action {step.action.action_type}")
