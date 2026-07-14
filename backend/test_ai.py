from app.agent.tools import extract_interaction

result = extract_interaction(
    "Today I met Dr Ravi. We discussed Product X. He was very interested."
)

print(result)