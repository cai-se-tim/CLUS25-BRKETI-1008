#!/usr/bin/env python3

# Load keys for model (if needed) and internet search
import os
from dotenv import load_dotenv
load_dotenv()

# Load LangGraph modules
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, List
from langchain_core.messages import SystemMessage, HumanMessage

# Agent state for Essay Writer
class AgentState(TypedDict):
    task: str
    plan: str
    draft: str
    critique: str
    content: List[str]
    revision_number: int
    max_revisions: int

# Loop termination
def should_continue(state):
    if state["revision_number"] > state["max_revisions"]:
        return END
    return "reflect"


from langchain.chat_models import init_chat_model
model = init_chat_model("ollama:llama3.2")

PLAN_PROMPT = """You are an expert writer tasked with writing a high level outline of an essay. Write such an outline for the user provided topic. Give an outline of the essay along with any relevant notes or instructions for the sections."""

def plan_node(state: AgentState):
    messages = [
        SystemMessage(content=PLAN_PROMPT), 
        HumanMessage(content=state['task'])
    ]
    response = model.invoke(messages)
    return {"plan": response.content}


from pydantic import BaseModel

class Queries(BaseModel):
    queries: List[str]

from tavily import TavilyClient
tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])

RESEARCH_PLAN_PROMPT = """You are a researcher charged with providing
information that can be used when writing the following essay. Generate a
list of search queries that will gather any relevant information. Only
generate 3 queries max."""

def research_plan_node(state: AgentState):
    messages = [
        SystemMessage(content=RESEARCH_PLAN_PROMPT),
        HumanMessage(content=state['task'])
    ]

    structured_model = model.with_structured_output(Queries)
    queries = structured_model.invoke(messages)

    # Use Tavily to execute the searches
    content = state['content'] if 'content' in state else []
    for q in queries.queries:
        response = tavily.search(query=q, max_results=2)
        for r in response['results']:
            content.append(r['content'])

    return {"content": content}


WRITER_PROMPT = """You are an essay assistant tasked with writing excellent
5-paragraph essays. Generate the best essay possible for the user's request
and the initial outline. If the user provides critique, respond with a
revised version of your previous attempts. Utilize all the information below
as needed: 

------

{content}"""

def generation_node(state: AgentState):
    # Content is the research results from 3 searches
    content = "\n\n".join(state['content'] or [])

    # Original ask and the generated plan
    prompt = f"{state['task']}\n\nHere is my plan:\n\n{state['plan']}"

    messages = [
        SystemMessage(content=WRITER_PROMPT.format(content=content)),
        HumanMessage(content=prompt)
    ]

    response = model.invoke(messages)
    return {
        "draft": response.content, 
        "revision_number": state.get("revision_number", 1) + 1
    }


REFLECTION_PROMPT = """You are a teacher grading an essay submission.
Generate critique and recommendations for the user's submission. Provide
detailed recommendations, including requests for length, depth, style, etc.
"""

def reflection_node(state: AgentState):
    messages = [
        SystemMessage(content=REFLECTION_PROMPT), 
        HumanMessage(content=state['draft'])
    ]
    response = model.invoke(messages)
    return {"critique": response.content}


RESEARCH_CRITIQUE_PROMPT = """You are a researcher charged with providing
information that can be used when making any requested revisions (as outlined
below). Generate a list of search queries that will gather any relevant
information. Only generate 3 queries max."""

def research_critique_node(state: AgentState):
    messages = [
        SystemMessage(content=RESEARCH_CRITIQUE_PROMPT),
        HumanMessage(content=state['critique'])
    ]    

    structured_model = model.with_structured_output(Queries)
    queries = structured_model.invoke(messages)

    # Use Tavily to execute the searches
    content = state['content'] if 'content' in state else []
    for q in queries.queries:
        response = tavily.search(query=q, max_results=2)
        for r in response['results']:
            content.append(r['content'])
    return {"content": content}


# Instantiate Graph
builder = StateGraph(AgentState)

# Add nodes
builder.add_node("planner", plan_node)
builder.add_node("research_plan", research_plan_node)
builder.add_node("generate", generation_node)
builder.add_node("reflect", reflection_node)
builder.add_node("research_critique", research_critique_node)

# Define "start"
builder.set_entry_point("planner")

# Static edges
builder.add_edge("planner", "research_plan")
builder.add_edge("research_plan", "generate")
builder.add_edge("reflect", "research_critique")
builder.add_edge("research_critique", "generate")

# Conditional edge
builder.add_conditional_edges(
    "generate", should_continue, 
    {END: END, "reflect": "reflect"}
)

graph = builder.compile()

thread = {"configurable": {"thread_id": "1"}}

initial_state = {
    "task": "what is the difference between langchain and langsmith",
    "max_revisions": 2,
    "revision_number": 1
}

for s in graph.stream(initial_state, thread):
    print(s)
