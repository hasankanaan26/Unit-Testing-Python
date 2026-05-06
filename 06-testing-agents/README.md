# 06 — Testing LangGraph agents

Testing an agent is different from testing regular code, because the LLM is a black box — you can't predict its exact output, and you don't want tests that hit a paid API on every run. The trick is to test **everything around** the LLM and **fake the LLM itself**.

## The agent we'll test

[agent.py](agent.py) is a tiny weather agent:

- One tool: `get_weather(city)` — returns a fixed string. In a real app this would hit an API.
- Two nodes: `call_model` (asks the LLM what to do) and `call_tool` (runs whatever tool the LLM asked for).
- A loop: model → tool → model → … until the LLM stops asking for tools.

Standard ReAct shape. Nothing exotic. The lesson is the testing pattern, not the agent.

## Rule #1: inject the LLM

This is the single most important pattern in this lesson. Look at the factory:

```python
def build_agent(llm, tools):
    llm_with_tools = llm.bind_tools(tools)
    ...
```

The LLM is a **parameter**. The factory does not call `ChatOpenAI()` itself. That means production code can pass in a real model, and tests can pass in a fake — without monkey-patching anything.

If you instantiate the LLM inside the graph, you are stuck. Inject it.

## Rule #2: use `GenericFakeChatModel`, not `MagicMock`

`MagicMock` looks tempting but breaks the moment you call `.bind_tools()` on it, because it doesn't implement the `BaseChatModel` interface. `langchain_core` ships `GenericFakeChatModel` for exactly this — it's a real chat model that returns scripted messages.

One small wrinkle: `GenericFakeChatModel.bind_tools` raises `NotImplementedError` on its own, because the fake doesn't actually need to know about tools. We add a tiny subclass with a no-op `bind_tools` so the agent's wiring code doesn't blow up:

```python
class FakeToolCallingChatModel(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self
```

Three lines. Use it everywhere you'd use `GenericFakeChatModel` for a tool-calling agent.

## Three layers of testing

We build up from "test the smallest piece" to "test the whole graph."

### Layer 1: test the tool as a plain function

Tools decorated with `@tool` are still ordinary Python. Test them directly:

```python
def test_get_weather_returns_a_temperature_string():
    result = get_weather.invoke({"city": "Beirut"})
    assert "Beirut" in result
    assert "°C" in result
```

That's it. No agent, no LLM, no graph.

### Layer 2: test a node in isolation

Nodes are functions: `(state) -> partial_state`. You can call them directly without compiling a graph. Here we test that `call_tool` actually executes the tool the LLM asked for:

```python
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
    assert "Beirut" in result["messages"][0].content
```

**The `tool_calls` dict is the part everyone gets wrong.** It needs four keys: `name`, `args`, `id`, `type`. Miss any one and LangGraph either silently does nothing or crashes confusingly. Memorize the shape.

### Layer 3: test the compiled graph end-to-end

For the full flow, build the graph with a fake LLM scripted to emit a tool call first, then a final answer:

```python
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
    llm = FakeToolCallingChatModel(messages=iter([tool_call_msg, final_msg]))

    agent = build_agent(llm=llm, tools=[get_weather])
    result = agent.invoke({"messages": [HumanMessage("Weather in Beirut?")]})

    tool_messages = [m for m in result["messages"] if m.type == "tool"]
    assert len(tool_messages) == 1
    assert "Beirut" in tool_messages[0].content
    assert result["messages"][-1].content == "It's sunny in Beirut."
```

The fake LLM yields `tool_call_msg` on the first invoke and `final_msg` on the second. The graph: calls the LLM (gets the tool call) → runs `get_weather` → calls the LLM again (gets the final answer) → stops. The test asserts the message history looks right.

## Common mistakes

- **Don't assert on exact LLM prose.** Real models paraphrase; tests on exact strings break the moment you swap models. Assert on structure (tool was called, key X is in state).
- **Don't use `MagicMock` for chat models.** It breaks on `bind_tools` and `with_structured_output`.
- **Don't construct `ChatOpenAI` inside the graph factory.** Inject it as a parameter.
- **Don't test "is the agent smart."** That's an eval, not a unit test — different tooling, different goals.

## Running it

```
pip install -r requirements.txt
pytest -v
```

---

For production agent quality, look up "evals" — that's a different topic.
