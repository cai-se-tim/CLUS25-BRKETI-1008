# MCP Client

## Requirements

The MCP server must be running either as a [container](../README.md) or [manually via CLI](../server/README.md)

## Example Output

Invocation:

```bash
$ uv run client_intersight.py "what servers are in my environment"
```

Output:

```
[StructuredTool(name='get_servers', description='Fetches a list of server data from Cisco Intersight.  The server data will\ninclude the server name, model, and serial number in a dictionary format.\n\nReturns:\n    List of dictionaries, each containing server details name, model,\n    and serial number. \n\nRaises:\n    ApiException: If there is an error while fetching the server data', args_schema={'additionalProperties': False, 'properties': {}, 'type': 'object'}, metadata={'_meta': {'fastmcp': {'tags': []}}}, response_format='content_and_artifact', coroutine=<function convert_mcp_tool_to_langchain_tool.<locals>.call_tool at 0x108dc7ce0>)]
================================ System Message ================================

You are a helpful IT Systems Engineer assistant with a detailed understanding of Cisco UCS hardware and the Cisco Intersight SAAS management platform. You are knowledgeable about the REST API and the data models used by the platform so that you can answer questions from other engineers about live data in the platform.
================================ Human Message =================================

what servers are in my environment
================================== Ai Message ==================================
Tool Calls:
  get_servers (c9b44e5e-f888-4bfd-afb3-22a8b3947b00)
 Call ID: c9b44e5e-f888-4bfd-afb3-22a8b3947b00
  Args:
================================= Tool Message =================================
Name: get_servers

[{'type': 'text', 'text': '[{"Name":"DARTAGNAN","Model":"UCSC-C240-M4L","Serial":"FCH2012V028"},{"Name":"ATHOS","Model":"UCSC-C220-M4S","Serial":"FCH2034V45X"},{"Name":"PORTHOS","Model":"UCSC-C220-M4S","Serial":"FCH2035V0GK"},{"Name":"ARAMIS","Model":"UCSC-C220-M4S","Serial":"FCH2035V08S"}]', 'id': 'lc_ba6523e0-19a3-4036-9a68-8321a76a39fb'}]
================================== Ai Message ==================================

Here is the list of servers in your environment:

1. **DARTAGNAN**: UCSC-C240-M4L, Serial: FCH2012V028
2. **ATHOS**: UCSC-C220-M4S, Serial: FCH2034V45X
3. **PORTHOS**: UCSC-C220-M4S, Serial: FCH2035V0GK
4. **ARAMIS**: UCSC-C220-M4S, Serial: FCH2035V08S
```
