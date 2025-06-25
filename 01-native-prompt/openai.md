# OpenAI Native Python SDK Example

An example of using Python and the OpenAI SDK to natively prompt a specific LLM that is hosted by OpenAI SaaS service.

See the [pre-requisites below](./openai.md#pre-requisites) to install and setup OpenAI before running this example.

## How to run this example

Since this native Python SDK leverages a SaaS service ([after creating the **.env** file with the API key](./openai.md#pre-requisites)), you simply invoke the script that then makes the direct API to the model service. Here, we are leveraging the OpenAI GPT-3.5-turbo model:

```bash
uv run native-openai.py
```

Approximate, example response:

```
That's a great question! The sky appears blue because of the way sunlight is scattered in the Earth's atmosphere. When sunlight reaches the Earth's atmosphere, it gets scattered in all directions by the gases and particles in the air. Blue light is scattered more than other colors because it travels as shorter, smaller waves. This is why we see the sky as blue during the day!
```

## Pre-Requisites

The use of OpenAI requires an API key for the OpenAI models. You must obtain this directly from OpenAI as part of account sign up and API key generation processes. You consume the API key via environment variables - but there are two routes to defining the environment variables:

1. Directly setting in the CLI (**export OPENAI_API_KEY=....**)
2. Using **python-dotenv** to set them via a **.env** file

You can use either path but, if you chose the direct route, you'll need to create an empty **.env** file (via **touch .env**) in order for the script to work correctly.

To use the **dotenv** approach, I have provided an [example dotenv file](./.example-env) to show you the file structure. Simply rename it to **.env** and place your API key in it. The **..env** is in the [Git ignore](../.gitignore) file to help prevent accidentally storing (and leaking) the credential.

Be sure to install the [global pre-requisites](./README.md#pre-requisites) before proceeding.

## References

- [OpenAI Python Library](https://github.com/openai/openai-python)
- [OpenAI Python Quickstart](https://github.com/openai/openai-quickstart-python?tab=readme-ov-file)
