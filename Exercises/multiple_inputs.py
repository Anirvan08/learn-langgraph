from typing import Dict, TypedDict
from langgraph.graph import StateGraph
import math

class AgentState(TypedDict):
    name: str
    values: list[int]
    operation: str
    result: str


def process_values(state: AgentState) -> AgentState:
    """ This function converts your input to the str output based on chosed operator
    """

    if state['operation'] == '+':
        state['result'] = f'Hey {state["name"]}, the addition of your values is, {sum(state["values"])}. '
    elif state['operation'] == '*':
        state['result'] = f"Hey {state['name']}, the multiplication of your values is, {math.prod(state['values'])} "
    else:
        state["result"] = "Invalid!"
    
    return state
    

graph = StateGraph(AgentState)

graph.add_node('processor', process_values)
graph.set_entry_point('processor')
graph.set_finish_point('processor')

app = graph.compile()


answers = app.invoke({'name': 'Anirvan', 'values': [1,2,3,4], 'operation': '+'})

print(answers['result'])
