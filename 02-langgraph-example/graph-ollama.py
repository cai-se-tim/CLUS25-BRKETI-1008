#!/usr/bin/env python3
"""
graph-ollama.py: An example of using LangGraph with an Ollama model.

This Python program shows how to abstract away the model specific chat
interfaces with a generic, LangGraph-based approach.
"""

from typing import Annotated

# Modules for model interfaces
from langchain.chat_models import init_chat_model
from typing_extensions import TypedDict

# Modules for graph construction and operation
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages

# State for the LangGraph chatbot, which holds the conversation messages.
class State(TypedDict):
    messages: Annotated[list, add_messages]

# Function representing the actions of the chatbot node in the graph.
def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}

# Build the graph
graph_builder = StateGraph(State)
llm = init_chat_model("ollama:llama3.2")

graph_builder.add_node("chatbot", chatbot)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()

# Define a prompt for the graph to process 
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

# Run the graph with the defined message
events = list(graph.stream({"messages": message}))
response = events[0]['chatbot']['messages'][0]

# Print the response from the model
print(response.content)
print(response)
