# ETL Copilot POC v3 (Ollama Offline)

## Features
- Fully offline LLM using Ollama
- Prompt → Fabric Pipeline REST payload
- ETL step-by-step breakdown
- Mock Fabric pipeline execution
- MCP-style command router

## Prerequisites
- Python 3.9+
- Ollama installed
- Model pulled: llama3.1:8b

## Run
1. Start Ollama:
   ollama serve

2. Install dependencies:
   pip install -r requirements.txt

3. Start API:
   uvicorn main:app --reload
