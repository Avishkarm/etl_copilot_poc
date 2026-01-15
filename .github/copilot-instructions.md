This repository is an ETL / orchestrator prototype with a small modular runtime. Use these notes to get productive quickly.

Project big picture
- The `mcp/` package contains the core modular components: adapters, execution, audit, host and planner.
- Flow: the host/orchestrator (`mcp/host/orchestrator.py` and `host/main.py`) invokes the `execution_engine` (`mcp/execution/execution_engine.py`) which looks up actions in `mcp/execution/action_registry.py`, runs steps, and uses `mcp/audit/audit_writer.py` for audit events.
- Adapters live under `mcp/adapters/*`. Platform adapters implement the base in `mcp/adapters/abstractions/platform_adapter.py` and are wired via `mcp/adapters/abstractions/adapter_factory.py`.

Key files to inspect when changing behavior
- `main.py` and `fabric_integration.py`: repository entry points for local runs.
- `mcp/host/orchestrator.py`: orchestrator logic and how plans are executed.
- `mcp/execution/execution_engine.py`: core execution loop and error handling patterns.
- `mcp/adapters/*`: how adapters implement and register capabilities. Look at `fabric_adapter.py` for an example.

Coding patterns & conventions (observed)
- Small modules: functions and classes are focused; prefer adding new modules under `mcp/` rather than large single files.
- Adapter pattern: subclass `PlatformAdapter` (see `mcp/adapters/abstractions/platform_adapter.py`) and register via `adapter_factory`.
- Execution steps are modeled as `ExecutionStep`/`ExecutionPlan` (`mcp/audit/execution_step.py`, `mcp/audit/execution_plan.py`). Keep these immutable where possible.
- Logging/audit: use `mcp/audit/audit_writer.py` for structured audit events rather than ad-hoc prints.

Developer workflows (commands)
- Install runtime deps: `pip install -r requirements.txt`
- Install dev linting/type tools: `pip install -r requirements-dev.txt`
- Run ruff (fast, auto-fixes available): `ruff check .` and `ruff format .` to auto-format.
- Run flake8 (style checks): `flake8` (uses `.flake8` config).
- Run mypy type checks: `mypy` or `mypy mcp` (config in `mypy.ini`).

Project-specific notes for AI agents
- When adding new adapter implementations, register them in the existing factory pattern; search for `adapter_factory` to find registration points.
- Prefer small, single-purpose functions and keep side-effects centralized in `execution_engine` and `audit_writer`.
- There are no unit tests in the repo; avoid assumptions about test harnesses. If adding tests, place them under `tests/` and mirror package layout.

When making changes
- Run linters and mypy locally before creating PRs. Use `ruff format .` then `ruff check .`, followed by `flake8` and `mypy`.
- Keep changes minimal and follow existing abstraction boundaries (don't move execution logic into adapters).

If anything here is unclear or you want this file expanded with examples or CI integration, say so and I'll update it.
