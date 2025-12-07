# Conditional Routing

from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentClass(TypedDict):
    name: str
    age: int
    result : str

def age_router(state: AgentClass) -> str:
    if state['age'] < 18:
        return 'underage'
    else:
        return 'adult'

def underage_route(state: AgentClass) -> dict:
   return {
    "result": f"{state['name']} is not adult"
}


def adult_route(state: AgentClass) -> dict:
    return {
    "result": f"{state['name']} is an adult"
}



graph = StateGraph(AgentClass)

graph.add_node('router', lambda state: state)
graph.add_node('underage', underage_route)
graph.add_node('adult', adult_route)

graph.add_edge(START, 'router')

graph.add_edge('underage', END)
graph.add_edge('adult', END)



graph.add_conditional_edges('router', age_router,  {
        "underage": "underage",
        "adult": "adult"
    })

app = graph.compile()

result = app.invoke({
    "name": "Anirvan",
    "age": 24,
    "result": ""
})

print(result["result"])
