from langgraph.graph import StateGraph
from langgraph.prebuilt import ToolNode
from .state import AgentState
from .nodes import decide_and_call_tool
from .nodes import tools

def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("agent", decide_and_call_tool)
    graph.add_node("tools", ToolNode(tools))

    graph.set_entry_point("agent")

    # If LLM calls tool → go to tool node
    graph.add_conditional_edges(
        "agent",
        lambda x: "tools" if x["messages"][-1].tool_calls else "__end__"
    )

    graph.add_edge("tools", "agent")

    return graph.compile()