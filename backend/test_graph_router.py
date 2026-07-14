from app.agent.graph import workflow

messages = [
    "I met Dr Ravi today.",
    "Show all interactions with Dr Ravi.",
    "Update interaction 8.",
    "Suggest follow-up.",
    "Summarize today's interaction."
]

for msg in messages:

    result = workflow.invoke(
        {
            "message": msg,
            "tool": "",
            "interaction": {},
            "result": {}
        }
    )

    print(result)