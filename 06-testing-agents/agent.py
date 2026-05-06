from typing import Annotated, TypedDict

from langchain_core.messages import AnyMessage, ToolMessage
from langchain_core.tools import tool
from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages


# @tool wraps a plain function with metadata (name, description, arg
# schema) the LLM uses to decide when to call it.
@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    return f"It's 24°C and sunny in {city}."


# Shared state passed between graph nodes. `add_messages` is a reducer:
# when a node returns {"messages": [...]} those messages are APPENDED to
# the existing list rather than overwriting it.
class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


# Returns a node function that runs whatever tool the LLM asked for.
# Exposed at module level so tests can build it directly without compiling
# the whole graph (see test_tool_node_executes_the_pending_tool_call).
def make_tool_node(tools):
    tools_by_name = {t.name: t for t in tools}

    def call_tool(state: AgentState) -> dict:
        # The LLM's last message contains tool_calls — execute each one
        # and produce a ToolMessage with the result.
        last = state["messages"][-1]
        outputs = []
        for call in last.tool_calls:
            result = tools_by_name[call["name"]].invoke(call["args"])
            outputs.append(ToolMessage(content=str(result), tool_call_id=call["id"]))
        return {"messages": outputs}

    return call_tool


# The LLM is INJECTED here, not constructed inside. That's what makes the
# agent testable — tests pass in a fake; production passes ChatOpenAI etc.
def build_agent(llm, tools):
    llm_with_tools = llm.bind_tools(tools)
    call_tool = make_tool_node(tools)

    # Calls the LLM with the message history and appends the response.
    def call_model(state: AgentState) -> dict:
        response = llm_with_tools.invoke(state["messages"])
        return {"messages": [response]}

    # Routing: if the last message has tool_calls, run the tool node next.
    # Otherwise the agent is done.
    def should_continue(state: AgentState) -> str:
        return "tool" if state["messages"][-1].tool_calls else END

    # Wire the graph: start at model, conditionally hop to tool, loop back.
    graph = StateGraph(AgentState)
    graph.add_node("model", call_model)
    graph.add_node("tool", call_tool)
    graph.set_entry_point("model")
    graph.add_conditional_edges("model", should_continue, {"tool": "tool", END: END})
    graph.add_edge("tool", "model")
    return graph.compile()
