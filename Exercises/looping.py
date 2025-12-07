from langgraph.graph import StateGraph, END, START
from typing import TypedDict, List
import random

class AgentState(TypedDict):
    name: str
    number: List[int]
    counter: int


def greeting_node(state: AgentState) -> dict:
    return{
        "name": f"Hi there, {state['name']}",
        "counter": state["counter"] if state['counter'] else 0

    }

def random_node(state: AgentState) -> dict:
    new_num = state['number'] + [random.randint(0,10)]

    return{
        'number' : new_num,
        'counter' : state['counter'] + 1
    }


def loop(state: AgentState) -> str:
    if state['counter'] < 5:
        print('Entering LOOP ', state['counter'])
        return 'LOOP'
    else:
        return 'EXIT'


graph = StateGraph(AgentState)

graph.add_node('greeting', greeting_node)
graph.add_node('random', random_node)

graph.add_edge(START, "greeting")
graph.add_edge("greeting", "random")

graph.add_conditional_edges(
    "random",
    loop,
    {
        "LOOP": "random",
        "EXIT": END
    }
)

app = graph.compile()

result = app.invoke({"name": "Anirvan", "number": [], "counter": -10})
print(result)

    