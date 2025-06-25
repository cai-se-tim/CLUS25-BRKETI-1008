#!/usr/bin/env python3

from dotenv import load_dotenv
load_dotenv()

import os
from openai import OpenAI
from openai.types.chat.chat_completion import ChatCompletion
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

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

completion: ChatCompletion = client.chat.completions.create(
  model="gpt-3.5-turbo", messages=message
)

print(completion.choices[0].message.content)

# import pprint
# pprint.pprint(completion)