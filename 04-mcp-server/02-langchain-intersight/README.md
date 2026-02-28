# LangChain example of (Intersight) tool calling

This script extends the foundational work of [extracting list of servers](../01-python-intersight/README.md) from Intersight using the Python SDK to instrument that code to be leveraged as a LangChain tool.

This script merely demonstrates that the model that has a list of tools available will choose the proper tool and suggest its use. It does not actually make a  tool call.

Note: the API key and the role to which it is bound provides the default scope of the information. For example, an "Account Administrator" key will see all systems; an organization bound role (with resource group restrictions) will only see those systems in the resource group.

## Script execution

```bash
uv run model_with_intersight.py "What server names are claimed in Intersight?"
```

Expected output is the model response indicating a tool call is required:

```
[{'name': 'get_servers', 'args': {'object': []}, 'id': '64de8063-a9b0-422a-99f6-0cc41e581524', 'type': 'tool_call'}]
```

## Pre-requisites

### Intersight API Keys

For this demonstration of the model reasoning that it needs additional tools, Intersight API access isn't strictly required.  However, since we are building on previous scripts and extending to demonstrate the ease of tool construction, this script will not run without the .env file populated based on the [.env.example](./.env.example) example provided.

### Python environment setup

In these repositories, I leverage [uv](https://docs.astral.sh/uv/) to record and manage dependencies. The virtual environment with the required dependencies will get generated automatically the first time you run the ''uv'' command.

Alternatively, you can manually build your own virtual environment using the [requirements.txt](./requirements.txt) that was generated from ''uv''.

## Directory Setup

These are notes to myself on how I set up this directory.

```bash
uv init --bare .
uv add intersight python-dotenv langchain langchain-ollama
```

And the ecosystem files:

```bash
uv export --format requirements.txt --output-file requirements.txt --quiet
uv export --format pylock.toml --output-file pylock.toml --quiet
uv export --format cyclonedx1.5 --output-file sbom.json --quiet
```
