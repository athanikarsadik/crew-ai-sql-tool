from typing import Annotated, Literal
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_core.messages import ToolMessage, HumanMessage
from langchain_openai import ChatOpenAI
import json
from tools.visualization_tool import visualize_data
from tools.sql_tools import query_sqldb
from tools.search_tools import search_tool

class State(TypedDict):
    messages: Annotated[list, add_messages]

def chatbot(state: State):
    # Dynamically choose the LLM based on the available tools (example)
    available_tools = [search_tool, query_sqldb, visualize_data]
    llm = ChatOpenAI(model="gpt-4o", temperature=0).bind_tools(available_tools)
    return {"messages": [llm.invoke(state["messages"])]}

class BasicToolNode:
    """A node that runs the tools requested in the last AIMessage."""

    def __init__(self, tools: list) -> None:
        self.tools_by_name = {tool.name: tool for tool in tools}

    def __call__(self, inputs: dict):
        if messages := inputs.get("messages", []):
            message = messages[-1]
        else:
            raise ValueError("No message found in input")
        outputs = []
        for tool_call in message.tool_calls:
            tool_result = self.tools_by_name[tool_call["name"]].invoke(
                tool_call["args"]
            )
            outputs.append(
                ToolMessage(
                    content=json.dumps(tool_result),
                    name=tool_call["name"],
                    tool_call_id=tool_call["id"],
                )
            )
        return {"messages": outputs}

# Register all available tools
all_tools = [search_tool, query_sqldb, visualize_data]
tool_node = BasicToolNode(tools=all_tools)

def should_continue(state: State) -> Literal["tools"]:
    messages = state['messages']
    last_message = messages[-1]
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "tools"
    if "visualize" in last_message.content.lower() or "chart" in last_message.content.lower() or "plot" in last_message.content.lower():
        return "tools" 
    return END

def route_by_intent(state: State):
    messages = state['messages']
    last_message = messages[-1]
    # Basic intent recognition: check for keywords
    if "visualize" in last_message.content.lower() or "chart" in last_message.content.lower() or "plot" in last_message.content.lower():
        return "tools"  
    return "chatbot" 

def create_agent_graph():
    graph_builder = StateGraph(State)
    graph_builder.add_node("chatbot", chatbot)
    graph_builder.add_node("tools", tool_node)
    graph_builder.add_conditional_edges(
        "chatbot",
        should_continue,
        ["tools", END],
    )
    graph_builder.add_edge("tools", "chatbot")
    graph_builder.add_edge(START, "chatbot")
    return graph_builder.compile()

agent_graph = create_agent_graph()