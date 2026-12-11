from app.agents.analyst import AnalystAgent

class ManagerAgent:
    """Coordinates the workflow. This starter version delegates to the analyst."""

    def __init__(self):
        self.analyst = AnalystAgent()

    def handle(self, task: str) -> dict:
        analysis = self.analyst.analyse(task)
        return {
            "manager": "Task received and routed.",
            "analysis": analysis,
            "next_steps": [
                "Developer agent: propose a patch",
                "Testing agent: validate the patch",
                "Reviewer agent: inspect quality and risks",
                "Human approval: approve before applying changes",
            ],
        }
