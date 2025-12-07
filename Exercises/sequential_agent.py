from  typing import Dict, TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    name: str
    age: int
    skills : list[str]
    result: str


def first_node(state: AgentState) -> AgentState:
    """This is first node for the graph"""

    state['result'] += f'Your name is {state["name"]}'
    return state

def second_node(state: AgentState) -> AgentState:
    """This is second node for the graph"""

    state['result'] += f', Your age is {state["age"], }'
    return state

def third_node(state: AgentState) -> AgentState:
    """This is third node for the graph"""

    state['result'] += f'Your have skills in  {state["skills"]}.'
    return state


graph = StateGraph(AgentState)

graph.add_node('first', first_node)
graph.add_node('second', second_node)
graph.add_node('third', third_node)

graph.set_entry_point('first')
graph.set_finish_point('third')

graph.add_edge('first', 'second')
graph.add_edge('second', 'third')

result = graph.compile()


answers = result.invoke({'name': 'Anirvan Goswamu',
                         'age' : 24,
                         'skills' : ['C++', 'backend', 'cloud'],
                         'result' : '' #because using += i need some value pre-initialized
                          })

print(answers['result'])