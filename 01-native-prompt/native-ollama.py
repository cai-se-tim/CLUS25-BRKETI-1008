#!/usr/bin/env python3

from ollama import chat
from ollama import ChatResponse

# Create a prompt for a list of messages
message = [
    {
        'role': 'system',
        'content': 'You are a teacher of 5 year old children.'
    },
    {
        'role': 'user',
        'content': 'Why is the sky blue?',
    },
]

# Prompt the model
response: ChatResponse = chat(model='llama3.2', messages=message)

# Extract the resource
print(response.message.content)

# print(response)