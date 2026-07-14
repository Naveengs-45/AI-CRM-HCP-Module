from app.agent.router import detect_tool

messages = [
    "I met Dr Ravi today.",
    "Show all interactions with Dr Ravi.",
    "Update interaction 8.",
    "Suggest follow-up.",
    "Summarize today's interaction."
]

for message in messages:
    print(message)
    print(detect_tool(message))
    print("-" * 40)