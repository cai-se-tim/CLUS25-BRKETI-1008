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

# Configuration Block for Environment Variables
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY    = os.getenv("INTERSIGHT_API_KEY")
API_SECRET = os.getenv("INTERSIGHT_API_SECRET")
BASE_URL   = os.getenv("INTERSIGHT_BASE_URL")

# Intersight specific Python requirements
from typing import List

from intersight_api_client import get_api_client
from intersight.api import compute_api
from intersight.rest import ApiException

# LangChain technologies
import sys
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.runnables import RunnableConfig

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

@tool
def get_servers() -> List[dict]:
    """
    Fetches a list of server data from Cisco Intersight.  The server data will
    include the server name, model, and serial number in a dictionary format.

    Returns:
        List of dictionaries, each containing server details name, model,
        and serial number. 

    Raises:
        ApiException: If there is an error while fetching the server data
    """

    # Create an API client connection object
    api_client = get_api_client(
        api_key_id=API_KEY, api_secret_file=API_SECRET, endpoint=BASE_URL
    )

    compute_api_instance = compute_api.ComputeApi(api_client)

    try:
        # Fetch the list of servers and their data
        api_response = compute_api_instance.get_compute_physical_summary_list()
        servers = [
            {
                "Name": server.name,
                "Model": server.model,
                "Serial": server.serial
            }
            for server in api_response.results
        ]
        return servers
    except ApiException as e:
        return f"Exception when calling ComputeApi.get_compute_physical_summaries(): {e}"

# Abstract model calls into function for use as a node
def invoke_model_with_tools(state: MessagesState, config: RunnableConfig) -> dict:
    """
    """

    # Pull model out of the configuration
    llm_with_tools = config["configurable"]["model"]

# This preserves thread_id, tags, metadata, run_id, etc.
    response = llm_with_tools.invoke(state["messages"], config=config)
    return {"messages": [response]}    

# Call the model with the prompt at the CLI
if __name__ == "__main__":

    # Identify the LLM Model to use
    llama_model = init_chat_model("llama3.2:latest", model_provider="ollama")

    # List of available tools
    tools = [get_servers]

    # Bind tools to the model
    llama_with_tools = llama_model.bind_tools(tools)

    # Get the user input from the command line
    if len(sys.argv) < 2:
        print(f"""Usage: {sys.argv[0]} 'prompt'""")
        sys.exit(1)

    user_input = HumanMessage(sys.argv[1])

    # Create the final prompt to send to the model
    prompt_to_model = [SYSTEM_PROMPT, user_input]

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
    messages = graph.invoke(
        {"messages": prompt_to_model},
        config=config
    )

    for m in messages['messages']:
        m.pretty_print()
