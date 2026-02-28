# Agentic Tools for External Data - framework tools and Model Context Protocol

This section introduces techniques for adding external data sources to enrich the context of the agent's prompt. Two different approaches are presented for the Cisco Live US 2025 BRKETI-1008 Agents 101 session:

1. Tool annotations built into framework
2. Model Context Protocol

In this repository, you'll find 3 examples to service those goals:

- As a baseline for the task to be conducted, a native [Python Intersight SDK based script](./01-python-intersight/README.md) is provided to call the Intersight service directly.
- The Python Intersight SDK functionality is augmented to work seamlessly within LangGraph as a [LangGraph tool for Intersight](./02-langgraph-intersight/README.md).
- The Python Intersight SDK scripting is converting to a minimal [Intersight MCP client and server](./03-mcp-03-mcp-intersight/README.md).

This directory structure is set up as a single UV project (04-mcp-server) with multiple workspaces (three examples above).  Navigate to each workspace and run the examples based on their individual documentation.


## References

- [ISCTL](https://github.com/cgascoig/isctl): Go based CLI for Intersight
- [Intersight Python SDK](https://github.com/CiscoDevNet/intersight-python)

- [AI Agents in LangGraph](https://learn.deeplearning.ai/courses/ai-agents-in-langgraph)
- [Tavily](https://www.tavily.com), [Tavily Docs](https://docs.tavily.com/welcome)

- [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro)
- [MCP Server](https://modelcontextprotocol.io/docs/learn/server-concepts)
- [Building MCP Servers](https://modelcontextprotocol.io/docs/develop/build-server)
- 