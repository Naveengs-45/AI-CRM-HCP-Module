from app.agent.graph import workflow

result = workflow.invoke(
    {
        "message": "Today I met Dr Ravi. We discussed Product X. He was interested.",
        "interaction": {},
        "result": {}
    }
)

print(result)