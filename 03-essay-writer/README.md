# Essay Writer Example

The Essay Writer example is intended to demonstrate one of the original "ReAct" loop architectures: "Reason and Act". The example architecture highlights the directed acyclic graph (DAG) origins of LangGraph, employing a strict workflow order of operations coupled with an agentic continuous improvement cycle.  The agent controlled actions in the figure below are the the critique, research, revise, and end portion of the graph:

![Essay Writer Architecture](./images/essay-writer-architecture.png)

The various prompts used for each node are shown in the architecture diagram. This particular variant of the Essay Writer leverages an Internet search service (Tavily) in a tool pattern but does not actually implement that using LangGraph's @tool decorator instrumentation.

Note: This example comes from the lesson and code presented in the Deep Learning's [AI Agents in LangGraph](https://learn.deeplearning.ai/courses/ai-agents-in-langgraph) course. This is definitely not my code. It is simply referenced to demonstrate key components of LangGraph's framework in the session.

I strongly encourage all attendee's to register (was free when I took the course) to learn all about AI agents - how to prompt, use tools, add human in the loop, and more.

## Invoking Essay Writer Agent 

The Python environment is defined and managed by [UV](https://docs.astral.sh/uv) so running the script within the required Python virtual environment is simply:

```bash
ollama stop llama3.2 && uv run python3 graph-ollama.py
```

Note: we force the model shutdown to ensure as clean a state as possible.  An example output as [Python data structure](./outputs/output.py) and a separate outpu as [console text](./outputs/console.output.txt) are provided from the separate runnings of this agentic workflow against [Ollama's Llama 3.2](https://ollama.com/library/llama3.2) model.

## Pre-requisites

This example assumes you are running on a MacOS laptop, using [Homebrew](https://brew.sh) to install software and their dependencies.  The common requirements for this directory are:

- [Python 3.13](https://python.org/)
- [uv](https://docs.astral.sh/uv)
- [Ollama](https://ollama.com)

You can install these manually or use the provide Brewfile as follows:

```bash
brew bundle install --file Brewfile.ollama
```

You'll need to ensure that you have Ollama installed and running as a service on your laptop. This can be done with the 

## Repository Setup Commands

Create the initial UV infrastructure for this particular essay writer and its Python dependencies.

```bash
uv init --name essay-writer --bare .
uv add langchain langgraph python-dotenv langchain-ollama tavily-python
```

After successful testing, create ecosystem artifacts (quiet surpresses stdout printing of the contents):

```bash
uv export --format requirements.txt --output-file requirements.txt --quiet
uv export --format pylock.toml --output-file pylock.toml --quiet
uv export --format cyclonedx1.5 --output-file sbom.json --quiet
```

## References

- [LangGraph 101](https://github.com/langchain-ai/langgraph-101)
- [AI Agents in LangGraph](https://learn.deeplearning.ai/courses/ai-agents-in-langgraph)
- [Tavily](https://www.tavily.com), [Tavily Docs](https://docs.tavily.com/welcome)
