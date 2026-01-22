from mcp.planner.planner_service import PlannerService
from mcp.validator.schema_validator import SchemaValidator
from mcp.validator.capability_validator import CapabilityValidator
from mcp.execution.execution_engine import ExecutionEngine
from mcp.execution.execution_context import ExecutionContext
from mcp.adapters.abstractions.adapter_factory import AdapterFactory
from mcp.adapters.adf.adf_adapter import ADFAdapter
from mcp.adapters.fabric.fabric_adapter import FabricAdapter
from mcp.audit.audit_writer import AuditWriter


class CopilotOrchestrator:
    def __init__(self):
        self.planner = PlannerService()
        self.schema_validator = SchemaValidator()
        self.capability_validator = CapabilityValidator()
        self.factory = AdapterFactory([ADFAdapter(), FabricAdapter()])
        self.audit = AuditWriter()

    def run(self, envelope):
        plan = self.planner.plan(envelope.prompt, envelope.platform)
        self.schema_validator.validate(plan)

        adapter = self.factory.get_adapter(plan.platform)
        # self.capability_validator.validate(plan, adapter.capabilities)

        ctx = ExecutionContext(dry_run=envelope.dry_run)
        engine = ExecutionEngine(adapter)
        # engine.execute(plan, ctx)

        self.audit.write(envelope, plan)
        return plan.dict()
