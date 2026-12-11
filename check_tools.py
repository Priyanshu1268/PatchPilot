from app.tools.workspace import read_workspace_file

try:
    content = read_workspace_file("../../.env")
    print(content)

except Exception as e:
    print("Access denied:", e)