# Ollama Native Python SDK Example

An example of using Python and the Ollama SDK to natively prompt a specific LLM that is hosted by the on-device Ollama service.

See the [pre-requisites below](./ollama.md#pre-requisites) to install and setup Ollama before running this example.

## How to run this example

In order to reset the state as much as possible, ensure that the model is stopped.

```bash
ollama stop llama3.2
```

In Python, connecting to the service and requesting a model will trigger a model download (if not already cached) and spin up of the model itself (if not already running). 

Invoke the native Ollama Python script with the UV built Python environment:

```bash
uv run native-ollama.py
```

Approximate, example response:

```text
That's such a great question, kids!

So, you know how we can see lots of different colors around us, like red, green, and yellow? Well, when sunlight comes from the sun, it has all those colors mixed together. But when that sunlight travels through the air in our atmosphere, something cool happens.

The tiny particles in the air, like tiny bits of gas and dust, start to bounce off the light and scatter it around. And guess what? They like to bounce blue light more than any other color!

So, when we look up at the sky, we see mostly the blue light that's been scattered all around us by those tiny particles. That's why the sky looks blue! It's like the whole sky is painted with a big blue brush.

But here's a fun fact: sometimes, during sunrise and sunset, the light has to travel through more of the atmosphere, which makes it bounce off even more. That's when we see some really beautiful pinks, oranges, and purples in the sky!
```

You can combine the two steps as follows for simplicity and speed:

```bash
ollama stop llama3.2 && uv run native-ollama.py
```

## Pre-Requisites

Be sure to install the [global pre-requisites](./README.md#pre-requisites) before proceeding.

- [uv](https://docs.astral.sh/uv)
- [Ollama](https://ollama.com)

```bash
brew bundle install --file Brewfile.ollama
```

Ensure that the Ollama service is running. There are a couple of way to do this in MacOS:

1. Confirm that the Llama icon is in menu bar
2. List the available models via command line (**ollama list**).  Will start Ollama if not already running in my experience.
3. Formally start the Ollama application via command (**open -a Ollama**).  If it's already running, it may switch desktops on you but otherwise cause no harm.

## References

- [Ollama Python Library](https://github.com/ollama/ollama-python)
- [Ollama Python Chat Example](https://github.com/ollama/ollama-python/blob/main/examples/chat.py)
