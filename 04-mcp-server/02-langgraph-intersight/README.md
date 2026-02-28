# LangGraph example of (Intersight) tool calling

This script extends the foundational work of creating [a tool for Intersight](../02-langchain-intersight/README.md) and extends those capabilities to build a basic ReACT pattern graph to call the tool that the model reasoned was required.

The output from this script contains a great deal of visibility into the prompting, reasoning, and results to illustrate the power of the tool calling pattern in agentic workflows.

Note: the API key and the role to which it is bound provides the default scope of the information. For example, an "Account Administrator" key will see all systems; an organization bound role (with resource group restrictions) will only see those systems in the resource group.

## Script execution

```bash
uv run graph_with_intersight.py "What server names are claimed in Intersight?"
```

### Expected Output

Once the graph has run to completion, the script prints out the prompt history:

The original ''SYSTEM'' prompt:

```
================================ System Message ================================

You are a helpful IT Systems Engineer assistant with a detailed understanding of Cisco UCS hardware and the Cisco Intersight SAAS management platform. You are knowledgeable about the REST API and the data models used by the platform so that you can answer questions from other engineers about live data in the platform.
```

The ''HUMAN'' prompt requesting information:

```
================================ Human Message =================================

What server names are claimed in Intersight?
```

The first ''AI'' inferencing response:

```
================================== Ai Message ==================================
Tool Calls:
  get_servers (88ad9ff6-35f4-4d39-a92c-b51d253bf779)
 Call ID: 88ad9ff6-35f4-4d39-a92c-b51d253bf779
  Args:
    fetch: true
```

The ''TOOL'' prompt containing output from the tool calling Intersight

```
================================= Tool Message =================================
Name: get_servers

[{"Name": "DARTAGNAN", "Model": "UCSC-C240-M4L", "Serial": "REPLACED"}, {"Name": "ATHOS", "Model": "UCSC-C220-M4S", "Serial": "REPLACED"}, {"Name": "PORTHOS", "Model": "UCSC-C220-M4S", "Serial": "REPLACED"}, {"Name": "ARAMIS", "Model": "UCSC-C220-M4S", "Serial": "REPLACED"}]
```

The final ''AI'' prompt summarizing the requested information:

```
================================== Ai Message ==================================

The server names claimed in Intersight are:

* DARTAGNAN
* ATHOS
* PORTHOS
* ARAMIS
```

## Pre-requisites

### Intersight API Keys

You must generate Intersight API credentials in order to access the API. The DevNet Learning Lab [Introduction to Cisco Intersight REST API](https://developer.cisco.com/learning/labs/cisco-intersight-rest-api-keys/introduction-to-the-cisco-intersight-rest-api/) does a FANTASTIC job of walking you through the generation of these credentials.

Once generated, use the [.env.example](./.env.example) file to create an actual .env file, with the proper credential information substituted.

### Python environment setup

In these repositories, I leverage [uv](https://docs.astral.sh/uv/) to record and manage dependencies. The virtual environment with the required dependencies will get generated automatically the first time you run the ''uv'' command.

Alternatively, you can manually build your own virtual environment using the [requirements.txt](./requirements.txt) that was generated from ''uv''.

## Directory Setup

These are notes to myself on how I set up this directory.

```bash
uv init --bare .
uv add intersight python-dotenv langchain langchain-ollama langgraph
```

And the ecosystem files:

```bash
uv export --format requirements.txt --output-file requirements.txt --quiet
uv export --format pylock.toml --output-file pylock.toml --quiet
uv export --format cyclonedx1.5 --output-file sbom.json --quiet
```
