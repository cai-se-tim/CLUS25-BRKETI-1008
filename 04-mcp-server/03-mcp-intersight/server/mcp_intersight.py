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

import sys

from fastmcp import FastMCP
mcp = FastMCP("Intersight")

@mcp.tool()
async def get_servers() -> List[dict]:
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
    mcp.run(transport="sse", port=60001, log_level="debug")
