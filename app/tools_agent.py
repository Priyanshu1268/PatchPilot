
from pathlib import Path
from ollama import chat

MODEL = "qwen2.5-coder:3b"

# The AI is only allowed to inspect files inside workspace.
ROOT = (Path(__file__).resolve().parent.parent / "workspace").resolve()

def safe_path(path: str) -> Path:
    """Resolve a path and prevent access outside workspace."""
    target = (ROOT / path).resolve()

    if not target.is_relative_to(ROOT):
        raise ValueError("Access outside workspace is not allowed")

    return target


def list_files(directory: str = ".") -> str:
    """List files in a repository directory."""
    folder = safe_path(directory)

    if not folder.is_dir():
        return "Directory not found"

    files = [
        str(item.relative_to(ROOT))
        for item in folder.rglob("*")
        if item.is_file()
    ]

    return "\n".join(files) if files else "No files found"


def read_file(path: str) -> str:
    """Read the contents of a repository file."""
    file_path = safe_path(path)

    if not file_path.is_file():
        return "File not found"

    if file_path.stat().st_size > 100_000:
        return "File too large to read"

    return file_path.read_text(encoding="utf-8")


def search_code(query: str) -> str:
    """Search for a keyword inside repository files."""
    results = []

    for file_path in ROOT.rglob("*"):
        if not file_path.is_file():
            continue

        if file_path.suffix not in [".py", ".js", ".java", ".ts", ".tsx"]:
            continue

        try:
            content = file_path.read_text(encoding="utf-8")

            for line_number, line in enumerate(content.splitlines(), start=1):
                if query.lower() in line.lower():
                    results.append(
                        f"{file_path.relative_to(ROOT)}:"
                        f"{line_number}: {line.strip()}"
                    )

        except UnicodeDecodeError:
            continue

    return "\n".join(results) if results else "No matches found"



# Map tool names to actual Python functions.
available_functions = {
    "list_files": list_files,
    "read_file": read_file,
    "search_code": search_code
}

# Give the AI access to these functions.
tools = [
    list_files,
    read_file,
    search_code
]

print("\nPatchPilot Repository Assistant")
print("Type 'exit' to stop.\n")

while True:
    user_task = input("Task: ")

    if user_task.lower() == "exit":
        break

    messages = [
        {
            "role": "system",
            "content": (
                "You are PatchPilot, a repository analysis assistant. "
                "Use the available tools to inspect repository files "
                "before answering code-related questions. "
                "Never claim you inspected a file unless you used a tool. "
                "You may only inspect files. Do not modify them."
            )
        },
        {
            "role": "user",
            "content": user_task
        }
    ]

    # Agent loop: ask the model, execute requested tools,
    # and send the results back to the model.
    for _ in range(5):
        response = chat(
            model=MODEL,
            messages=messages,
            tools=tools
        )

        messages.append(response.message)

        tool_calls = response.message.tool_calls

        if not tool_calls:
            print("\nPatchPilot:", response.message.content)
            break

        for tool_call in tool_calls:
            name = tool_call.function.name
            arguments = tool_call.function.arguments

            print(f"\n[Using tool: {name}]")
            print("[Arguments]:", arguments)

            function = available_functions.get(name)

            if function:
                try:
                    result = function(**arguments)
                except Exception as error:
                    result = f"Tool error: {error}"
            else:
                result = "Unknown tool"

            messages.append({
                "role": "tool",
                "tool_name": name,
                "content": str(result)
            })

    else:
        print("Stopped: maximum tool-call rounds reached.")
