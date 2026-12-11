# PatchPilot

A local-first, human-approved multi-agent software engineering assistant.

## Architecture

```text
User
  |
  v
FastAPI API (app/main.py)
  |
  v
Manager Agent (app/agents/manager.py)
  |---- Analyst Agent   -> inspect the workspace
  |---- Developer Agent -> propose code changes
  |---- Testing Agent   -> run approved tests (planned)
  |---- Reviewer Agent  -> review proposed changes (planned)
  |
  v
Human approval gate (planned before applying edits)
  |
  v
Workspace tools (app/tools/)
```

## Project layout

- `app/agents/`: individual agent roles
- `app/tools/`: tightly scoped workspace tools
- `app/models/`: request/response schemas
- `workspace/`: place a small test codebase here
- `tests/`: automated tests
- `data/`: local task history/database files (ignored by Git)
- `prompts/`: agent system prompts

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

## Safety status

This is an initial scaffold, not an autonomous code-editing system yet.
- Workspace tools are restricted to the `workspace/` directory.
- No shell/terminal execution tool is exposed to agents.
- No files are modified by the current starter API.
- Add a human approval step before implementing any file-writing feature.

## Suggested first task

Put a tiny Python project in `workspace/`, start the API, and send a task to
`POST /tasks` to see the Manager -> Analyst flow.
