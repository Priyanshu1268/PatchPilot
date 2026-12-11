from app.tools.workspace import list_workspace_files, search_workspace

class AnalystAgent:
    """Inspects only files inside the designated workspace directory."""

    def analyse(self, task: str) -> dict:
        files = list_workspace_files()
        matches = search_workspace(task)
        return {
            "task_understood": task,
            "workspace_files": files,
            "search_matches": matches,
            "note": "Initial keyword-based analysis; connect a local LLM later.",
        }
