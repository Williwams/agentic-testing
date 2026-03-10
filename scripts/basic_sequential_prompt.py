from litellm import completion
from typing import List, Dict
from dotenv import load_dotenv
import os

load_dotenv("../.env")  # loads .env from current directory


def generate_response(messages: List[Dict]) -> str:
    """Call LLM to get response"""
    response = completion(
        model="claude-sonnet-4-5-20250929",
        messages=messages,
        max_tokens=1024
    )
    return response.choices[0].message.content

import json

what_to_help_with = input("What do you want help creating?\n")

messages = [
    {"role": "system",
     "content": "You are an expert software engineer that writes clean functional code. Only return the python code without feedback or labels."},
    {"role": "user", "content": what_to_help_with}
]


response = generate_response(messages)
print(f'initial request\n {response}')
messages.append({"role": "assistant", "content": response})
messages.append({"role": "user", "content": "Please add documentation to this output"})
response = generate_response(messages)
print(f'add documentation\n {response}')
messages.append({"role": "assistant", "content": response})
messages.append({"role": "user", "content": "Please update this to add test cases using Python's unittest framework"})
response = generate_response(messages)
print(f'testable\n {response}')

        