# Intersight MCP Example

This third coding example demonstrates how to augment and uplift an Intersight Python script to convert it into an agentic tool consumed via the Model Context Protocol. 

The Intersight Python functionality is modified with the various annotations and tooling to become an [MCP server](server/README.md).

The agent would then be instrumented to function as an [MCP client](client/README.md), embedded with the MCP server location, MCP client setup and leveraging the FastMCP modules to make the necessary requests of the MCP server.

This example shows how to establish a standalone, self contained MCP server that would get deployed in a typical enterprise environment. The MCP server will expose a service port (6001) and operate in a classic client/server service model.

In all production environments, this MCP server design would be deployed and managed in standard cloud native application patterns (CI/CD application development, Kubernetes deployment for scale up/scale down, etc.). This demo can mimic that behavior if you build the agent as a [container](./container.md) and run it locally on Docker.

However, for simplicity's sake, the primary approach this demo takes is to run the MCP Server [manually on the CLI](server/README.md).  To do so, you'll need a second terminal window to start and maintain the MCP server process. Then in the primary terminal, you'll run the MCP client software [on the local CLI](client/README.md).

## Benefit and Risk 

The good:
- With the MCP architecture, the secrets needed to access Intersight can be managed safely by an infrastructure team that provides the Intersight service. The agents themselves no longer need to manage an array of secrets.

The bad:
- All agents consuming that MCP service will have the same level of access to Intersight. For credentials with minimal access, this reduces the range of agents that can use the server.  For credentials with excessive access, agents now assume the access control responsibilities which opens additional attack surface concerns.
