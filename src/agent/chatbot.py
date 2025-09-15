"""
Author: linqibin
Date: 2025-08-13 08:51:58
LastEditors: linqibin
LastEditTime: 2025-08-13 11:53:57
Description: 

Copyright (c) 2025 by 智慧空间研究院/金地空间科技, All Rights Reserved. 
"""

"""LangGraph single-node graph template.

Returns a predefined response. Replace logic and configuration as needed.
"""

from langgraph.graph import StateGraph, START
from typing import Annotated, TypedDict, Sequence
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

from dotenv import load_dotenv
import os
load_dotenv()

llm = ChatOpenAI(
    model=os.environ["MODEL_NAME"],
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["BASE_URL"],
    temperature=0,
)

search_engine = TavilySearch(max_results=2)

tools = [search_engine]

tool_node = ToolNode(tools=tools)

llm_with_tools = llm.bind_tools(tools)

class State(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]


def chatbot(state: State) -> str:
    return { "messages": [llm_with_tools.invoke(state["messages"])] }


graph = (
    StateGraph(State)
    .add_node('chatbot', chatbot)
    .add_node('tools', tool_node)
    .add_edge(START, 'chatbot')
    .add_conditional_edges('chatbot', tools_condition)
    .add_edge('tools', 'chatbot')
    .compile(name="chatbot")
)
