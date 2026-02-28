#!/usr/bin/env python3
"""
This simple script demonstrates how to use the Intersight API to retrieve a 
list of servers and their details such as name, model, and serial number.

The example code here forms the basis of an LangChain/LangGraph tool function
to be used by LLM Chat Models.

Note: the API key and the role to which it is bound provides the default
scope of the information. For example, an "Account Administrator" key will
see all systems; an organization bound role (with resource group restrictions)
will only see those systems in the resource group.
"""

# LangChain technologies
import sys
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

SYSTEM_PROMPT = SystemMessage((
    "You are a helpful IT Systems Engineer assistant with a detailed "
    "understanding of Cisco UCS hardware and the Cisco Intersight SAAS "
    "management platform. You are knowledgeable about the REST API and "
    "the data models used by the platform so that you can answer questions "
    "from other engineers about live data in the platform."
))

# LangGraph technologies
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition

# MCP Client
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.runnables import RunnableConfig


# Abstract model calls into function for use as a node
def invoke_model_with_tools(state: MessagesState, config: RunnableConfig) -> dict:
    """
    """

    # Pull model out of the configuration
    llm_with_tools = config["configurable"]["model"]

    return {"messages": [llm_with_tools.invoke(state["messages"])]}


async def main():
    # Get the user input from the command line
    if len(sys.argv) < 2:
        print(f"""Usage: {sys.argv[0]} 'prompt'""")
        sys.exit(1)

    # Get user prompt from CLI
    user_input = HumanMessage(sys.argv[1])

    # Create the final prompt to send to the model
    prompt_to_model = [SYSTEM_PROMPT, user_input]

    # Create MCP client
    client = MultiServerMCPClient(
        {
            "intersight": { 
                "url": "http://localhost:60001/sse",
                 "transport": "sse"
                 }
        }
    )

    # Test connection by fetching available tools
    tools = await client.get_tools()
    print(tools)

    llama_model = init_chat_model("llama3.2:latest", model_provider="ollama")
    llama_with_tools = llama_model.bind_tools(tools)

    # Build the graph to map the workflow
    intersight_graph = StateGraph(MessagesState)
    intersight_graph.add_node("llm_with_tools", invoke_model_with_tools)
    intersight_graph.add_node("tools", ToolNode(tools))

    intersight_graph.add_edge(START, "llm_with_tools")
    intersight_graph.add_conditional_edges("llm_with_tools", tools_condition)

    intersight_graph.add_edge("tools", "llm_with_tools")
    graph = intersight_graph.compile()

    # Create configuration that passes the model
    config = { "configurable": { "model": llama_with_tools } }

    # Invoke graph with configuration
    messages = await graph.ainvoke({"messages": prompt_to_model}, config=config)

    for m in messages['messages']:
        m.pretty_print()

# Call the model with the prompt at the CLI
if __name__ == "__main__":
    asyncio.run(main())
