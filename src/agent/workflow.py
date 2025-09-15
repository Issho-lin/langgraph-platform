"""
Author: linqibin
Date: 2025-08-13 15:15:08
LastEditors: linqibin
LastEditTime: 2025-08-13 15:32:45
Description: 

Copyright (c) 2025 by 智慧空间研究院/金地空间科技, All Rights Reserved. 
"""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph


def reducer(pre: str, cur: str) -> str:
    return pre + ', ' + cur


class State(TypedDict):
    x: Annotated[str, reducer]
    y: Annotated[str, reducer]


def Node_A(state: State) -> str:
    return {"x": state["x"] + state["y"]}


def Node_B(state: State) -> str:
    return {"x": state["x"] + state["y"]}


def Node_C(state: State) -> str:
    return {"y": state["x"] + state["y"]}


def Node_D(state: State) -> str:
    return {"y": state["x"], "x": state["y"]}


graph = (
    StateGraph(State)
    .add_node(Node_A)
    .add_node(Node_B)
    .add_node(Node_C)
    .add_node(Node_D)
    .add_edge("__start__", "Node_A")
    .add_edge("Node_A", "Node_B")
    .add_edge("Node_B", "Node_C")
    .add_edge("Node_C", "Node_D")
    .compile(name="New Graph")
)
