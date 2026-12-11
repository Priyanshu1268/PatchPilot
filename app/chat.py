
from ollama import chat

MODEL = "qwen2.5-coder:3b"

print("Welcome to PatchPilot AI!")
print("Type 'exit' to stop.\n")

while True:
    user_prompt = input("You: ")

    if user_prompt.lower() == "exit":
        print("Goodbye!")
        break

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    print("\nAI:", response.message.content)
    print()
