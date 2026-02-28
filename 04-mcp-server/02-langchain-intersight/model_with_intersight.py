#!/usr/bin/env python3
"""
This simple script demonstrates how to use the Intersight API to retrieve a 
list of servers and their details such as name, model, and serial number.

The example code here forms the basis of an LangChain/LangGraph tool function
to be used by LLM Chat Models.

This script merely demonstrates that the model that has a list of tools available
will choose the proper tool and suggest its use. It does not actually make a 
tool call.

Note: the API key and the role to which it is bound provides the default
scope of the information. For example, an "Account Administrator" key will
see all systems; an organization bound role (with resource group restrictions)
will only see those systems in the resource group.
"""

# Configuration Block for Environment Variables
import os
from dotenv import load_dotenv
from pprint import pprint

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

SYSTEM_PROMPT = SystemMessage((
    "You are a helpful IT Systems Engineer assistant with a detailed "
    "understanding of Cisco UCS hardware and the Cisco Intersight SAAS "
    "management platform. You are knowledgeable about the REST API and "
    "the data models used by the platform so that you can answer questions "
    "from other engineers about live data in the platform."
))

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


# Call the model with the prompt at the CLI
if __name__ == "__main__":

    # Identify the LLM Model to use
    llama_model = init_chat_model("llama3.2:latest", model_provider="ollama")

    # List of available tools
    tools = [get_servers]

    # Bind tools to the model
    llama_with_tools = llama_model.bind_tools(tools)

    if len(sys.argv) < 2:
        print(f"""Usage: {sys.argv[0]} 'prompt'""")
        sys.exit(1)

    # Provide input from a user
    user_input = HumanMessage(sys.argv[1])

    # Create the final prompt to send to the model
    prompt_to_model = [SYSTEM_PROMPT, user_input]

    # Get the model's response
    response: AIMessage = llama_with_tools.invoke(prompt_to_model)
    if response.content:
        print(response.content)
    else:
        print(response.tool_calls)
