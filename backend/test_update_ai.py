from app.agent.tools import extract_update_request

result = extract_update_request(
    "Update interaction 8. Change the sentiment to Neutral."
)

print(result)