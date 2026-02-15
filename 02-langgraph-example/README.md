# LangGraph Example of a Simple Chatbot using Ollama

This example is a very basic "conversion" of the previous [Ollama native Python SDK](../01-native-prompt/ollama.md) application to use the LangGraph framework to perform the same task. The purpose of this example is simply to show the necessary differences to go from native SDK to LangGraph based AI model execution.

For easy reference, the message sent to the model will have the prompt components below.

System prompt:

```text
You are a teacher of 5 year old children.
```

User prompt:

```text
Why is the sky blue?'
```

## Invoking LangGraph

The Python environment is defined and managed by [UV](https://docs.astral.sh/uv) so running the script within the required Python virtual environment is simply:

```bash
ollama stop llama3.2 && uv run python3 graph-ollama.py
```

Approximate, example response:

```text
Kids! Today, we're going to talk about something really cool - the sky!

So, you know how the sky looks blue, right? That's because of something called light scattering. When sunlight enters Earth's atmosphere, it encounters tiny molecules of gases like nitrogen and oxygen. These molecules are very good at bouncing the light around.

Imagine you're playing with a big box of crayons. You throw one crayon up in the air, and it scatters all over the place, right? That's kind of what happens with the sunlight and those tiny molecules in the atmosphere!

The blue light gets bounced around more than any other color because it has a shorter wavelength. So, when we look up at the sky, our eyes see mostly that blue light, making it look blue to us!

But, did you know that the sky can look different colors at different times of day? Like, during sunrise and sunset, it can look more red or orange. That's because the sun is higher in the sky, so we're seeing more of its longer-wavelength light.

Wow, kids! You're now experts on why the sky looks blue!
```

## Pre-Requisites

This example assumes you are running on a MacOS laptop, using [Homebrew](https://brew.sh) to install software and their dependencies.  The common requirements for this directory are:

- [Python 3.13](https://python.org/)
- [uv](https://docs.astral.sh/uv)
- [Ollama](https://ollama.com)

You can install these manually or use the provide Brewfile as follows:

```bash
brew bundle install --file Brewfile.ollama
```

## Repository setup commands (author's notes)

These are the author's notes for how he built this repository.  Not necessary for you to use these commands but may be insightful on how this environment was set up.

```bash
uv init --name langgraph-prompt --bare .
uv add python-dotenv langgraph langchain-ollama
```

Create ecosystem artifacts:

```bash
uv export --format requirements.txt --output-file requirements.txt
uv export --format pylock.toml --output-file pylock.toml
uv export --format cyclonedx1.5 --output-file sbom.json
```

## References

- [LangGraph 101](https://github.com/langchain-ai/langgraph-101)
- [LangGraph Adaptive RAG](https://langchain-ai.github.io/langgraph/tutorials/rag/langgraph_adaptive_rag_local/)
- [LangChain init_chat_model](https://python.langchain.com/docs/how_to/chat_models_universal_init/)
