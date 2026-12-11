from pathlib import Path

# Resolve workspace relative to the project root, not the caller's current directory.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
WORKSPACE = (PROJECT_ROOT / "workspace").resolve()
WORKSPACE.mkdir(exist_ok=True)

def _safe_path(relative_path: str) -> Path:
    candidate = (WORKSPACE / relative_path).resolve()
    if candidate != WORKSPACE and WORKSPACE not in candidate.parents:
        raise ValueError("Path is outside the PatchPilot workspace.")
    return candidate

def list_workspace_files() -> list[str]:
    return sorted(
        str(path.relative_to(WORKSPACE))
        for path in WORKSPACE.rglob("*")
        if path.is_file()
    )

def read_workspace_file(relative_path: str) -> str:
    path = _safe_path(relative_path)
    if not path.is_file():
        raise FileNotFoundError(relative_path)
    return path.read_text(encoding="utf-8")

def search_workspace(query: str) -> list[dict]:
    if not query.strip():
        return []
    results = []
    for relative in list_workspace_files():
        try:
            content = read_workspace_file(relative)
        except (UnicodeDecodeError, OSError, ValueError):
            continue
        for line_number, line in enumerate(content.splitlines(), start=1):
            if query.casefold() in line.casefold():
                results.append({
                    "file": relative,
                    "line": line_number,
                    "text": line.strip()[:300],
                })
    return results[:100]
