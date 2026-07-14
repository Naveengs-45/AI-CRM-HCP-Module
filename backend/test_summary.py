from app.agent.tools import summarize_interaction

result = summarize_interaction(
    """
Today I met Dr Ravi.
We discussed Product X.
He requested clinical trial data.
He was very interested.
"""
)

print(result)