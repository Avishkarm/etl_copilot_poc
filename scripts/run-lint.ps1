#!/usr/bin/env pwsh
Set-StrictMode -Version Latest

Write-Host "Running format (ruff) and lint checks..."
python -m ruff format .
python -m ruff check .
python -m flake8 .
python -m mypy
