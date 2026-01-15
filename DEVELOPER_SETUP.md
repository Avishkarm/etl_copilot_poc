# Developer setup & linting

Install runtime and developer dependencies:

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

Single-command helpers

- Unix / WSL / Git Bash: use the included `Makefile`:

```bash
make format   # runs ruff format to auto-fix formatting
make lint     # runs ruff check, flake8 and mypy
```

- Windows (PowerShell): run the helper script:

```powershell
.\scripts\run-lint.ps1
```

Configuration notes

- Virtual environments: `venv` and `.venv` are excluded from linters (`pyproject.toml`, `.flake8`).
- Lint/type configuration files: `pyproject.toml`, `.flake8`, `mypy.ini`.
