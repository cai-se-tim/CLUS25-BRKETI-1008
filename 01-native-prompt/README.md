# Native SDK Prompt Example

This directory contains examples of invoking AI models using those models native Python SDKs. Those examples are:

- [Ollama](./ollama.md)
- [OpenAI](./openai.md)

All the examples use the following prompt messages:

System prompt:

```text
You are a teacher of 5 year old children.
```

User prompt:

```text
Why is the sky blue?'
```

Somewhat cleaned up and sanitized outputs from the returned Python data structure results are stored in the [outputs](./outputs/) directory but they are not valid Python or markup text.

## Pre-Requisites

All the examples assume you are running on a MacOS laptop, using [Homebrew](https://brew.sh) to install software and their dependencies.  The common requirements for this directory are:

- [Python 3.13](https://python.org/)
- [uv](https://docs.astral.sh/uv)

You can install these manually or use the provide Brewfile as follows:

```bash
brew bundle install --file Brewfile.native
```

There is a single UV project that has been created to support all native SDK examples in this directory. This permits the simpler usage examples for **uv run** without breaking out each and every SDK into its own separate project.

## References

- [HomeBrew](https://brew.sh)
- [uv](https://docs.astral.sh/uv)
- [python-dotenv](https://github.com/theskumar/python-dotenv)

## Repository setup commands (author's notes)

These are the author's notes for how he built this repository.  Not necessary for you to use these commands but may be insightful on how this environment was set up.

```bash
uv init --name native-prompt --bare .
uv add python-dotenv ollama openai
```
