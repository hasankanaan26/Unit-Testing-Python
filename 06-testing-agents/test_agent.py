from pathlib import Path
import sys

from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage, HumanMessage

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agent import build_agent, get_weather, make_tool_node


# GenericFakeChatModel doesn't implement bind_tools — it raises
# NotImplementedError. We add a no-op so the agent's wiring code doesn't
# blow up. The fake just yields scripted messages; it doesn't need to
# actually know about the tools.
class FakeToolCallingChatModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


# LAYER 1: a tool is just a Python function. Test it directly — no agent,
# no LLM, no graph.
def test_get_weather_returns_a_temperature_string():
    result = get_weather.invoke({"city": "Beirut"})
    assert "Beirut" in result
    assert "°C" in result


# LAYER 2: a single graph node, called as an ordinary function. We hand-
# craft the state with a tool_calls dict — the FOUR keys (name, args,
# id, type) are required. Miss any one and LangGraph fails confusingly.
def test_tool_node_executes_the_pending_tool_call():
    call_tool = make_tool_node([get_weather])
    state = {
        "messages": [
            AIMessage(
                content="",
                tool_calls=[{
                    "name": "get_weather",
                    "args": {"city": "Beirut"},
                    "id": "abc",
                    "type": "tool_call",
                }],
            )
        ]
    }

    result = call_tool(state)

    assert len(result["messages"]) == 1
    tool_msg = result["messages"][0]
    assert "Beirut" in tool_msg.content
    # The tool message's id must match the original tool_call's id, so the
    # LLM can correlate the request and the result on the next turn.
    assert tool_msg.tool_call_id == "abc"


# LAYER 3: full graph, end-to-end, with a scripted fake LLM.
# Turn 1 of the loop: the LLM emits a tool call.
# Turn 2: after the tool runs, the LLM emits the final answer.
def test_agent_calls_weather_tool_then_returns_answer():
    tool_call_msg = AIMessage(
        content="",
        tool_calls=[{
            "name": "get_weather",
            "args": {"city": "Beirut"},
            "id": "1",
            "type": "tool_call",
        }],
    )
    final_msg = AIMessage(content="It's sunny in Beirut.")
    # GenericFakeChatModel takes an iterator of messages and yields one
    # per .invoke() call.
    llm = FakeToolCallingChatModel(messages=iter([tool_call_msg, final_msg]))

    agent = build_agent(llm=llm, tools=[get_weather])
    result = agent.invoke({"messages": [HumanMessage("Weather in Beirut?")]})

    # Assert on STRUCTURE (was the tool called? what came back? what's
    # the final message?) — never on exact LLM prose, which would break
    # the moment you swap in a real model.
    tool_messages = [m for m in result["messages"] if m.type == "tool"]
    assert len(tool_messages) == 1
    assert "Beirut" in tool_messages[0].content
    assert result["messages"][-1].content == "It's sunny in Beirut."
