'''
Author: linqibin
Date: 2025-08-13 08:51:58
LastEditors: linqibin
LastEditTime: 2025-08-13 11:09:53
Description: 

Copyright (c) 2025 by 智慧空间研究院/金地空间科技, All Rights Reserved. 
'''
"""LangGraph single-node graph template.

Returns a predefined response. Replace logic and configuration as needed.
"""

from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

from dotenv import load_dotenv
import os
load_dotenv()

import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),  '..')))

from tools.get_current_time import get_current_time
from tools.get_weather import get_weather
from utils.generate_jwt import generate_jwt

search_engine = TavilySearch(max_results=2)

llm = ChatOpenAI(
    model=os.environ["MODEL_NAME"],
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["BASE_URL"],
    temperature=0,
)

graph = create_react_agent(
    model=llm,  
    tools=[get_current_time, get_weather, search_engine],  
    prompt="You are a helpful assistant.",
)