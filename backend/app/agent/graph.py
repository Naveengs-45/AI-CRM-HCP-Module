import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END

from app.agent.state import AgentState
from app.agent.router import detect_tool

load_dotenv()

from app.agent.llm import llm

# llm = ChatGroq(
#     api_key=os.getenv("GROQ_API_KEY"),
#     model=os.getenv("MODEL_NAME"),
# )


from app.agent.tools import extract_interaction


def extract_node(state: AgentState):

    data = extract_interaction(state["message"])

    state["interaction"] = data

    return state




graph = StateGraph(AgentState)

graph.add_node("extract", extract_node)

graph.set_entry_point("extract")

graph.add_edge("extract", END)

workflow = graph.compile()



def router_node(state: AgentState):

    result = detect_tool(state["message"])

    state["tool"] = result["tool"]

    return state


graph = StateGraph(AgentState)

graph.add_node("router", router_node)

graph.set_entry_point("router")


def choose_tool(state: AgentState):

    return state["tool"]


graph.add_conditional_edges(
    "router",
    choose_tool,
    {
        "log_interaction": END,
        "lookup_hcp": END,
        "edit_interaction": END,
        "followup": END,
        "summary": END,
    }
)