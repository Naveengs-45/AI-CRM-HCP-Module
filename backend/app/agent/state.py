# from typing import TypedDict


# class AgentState(TypedDict):
#     message: str
#     interaction: dict
#     result: dict


from typing import TypedDict


class AgentState(TypedDict):
    message: str
    tool: str
    interaction: dict
    result: dict