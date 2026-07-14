import json

from app.agent.llm import llm


def detect_tool(user_input: str):

    prompt = f"""
You are an AI router.

Choose ONLY ONE tool.

Available tools:

1. log_interaction
2. lookup_hcp
3. edit_interaction
4. followup
5. summary

Return ONLY JSON.

Example:

{{"tool":"lookup_hcp"}}

User:

{user_input}
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()

    return json.loads(content)