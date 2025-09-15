'''
Author: linqibin
Date: 2025-08-13 08:51:58
LastEditors: linqibin
LastEditTime: 2025-08-13 10:01:40
Description: 

Copyright (c) 2025 by 智慧空间研究院/金地空间科技, All Rights Reserved. 
'''
"""New LangGraph Agent.

This module defines a custom graph.
"""

from agent.graph import agent
from chatbot.graph import chatbot
from workflow.graph import workflow

__all__ = ["agent", "chatbot", 'workflow']
