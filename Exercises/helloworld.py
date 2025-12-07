from typing import Dict, TypedDict
from langgraph.graph import StateGraph

class AgentState(TypedDict):
    message : str

def greeting_node(state : AgentState) -> AgentState:
    """ Simple message to add a greeting node
    """
    state['message'] = 'Hey ' + state['message'] + ' , This is my first LangGraph code.'

    return state


graph = StateGraph(AgentState)

graph.add_node('gretter', greeting_node)

graph.set_entry_point('gretter')
graph.set_finish_point('gretter')

app = graph.compile()

result = app.invoke({'message': 'Anirvan Goswami'})

print(result['message'])