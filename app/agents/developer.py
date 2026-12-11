class DeveloperAgent:
    """Placeholder for generating proposed patches. Does not edit files."""

    def propose_changes(self, task: str, analysis: dict) -> dict:
        return {
            "task": task,
            "proposed_patch": None,
            "status": "not_implemented",
            "safety": "No files were changed.",
        }
