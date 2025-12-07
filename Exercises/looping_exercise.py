from langgraph.graph import StateGraph, END, START
from typing import TypedDict, List
import random

class AgentState(TypedDict):
    player_name: str
    guesses: List[int]
    attempts: int
    lower_bound: int
    upper_bound: int
    target_number: int
    hint: str

def set_up(state: AgentState) -> dict:
    print("Setting up the game...")
    print(f"Hello {state['player_name']}! I'm thinking of a number between {state['lower_bound']} and {state['upper_bound']}. Can you guess it?")
    return {
        'player_name' : f"Hii {state['player_name']}, lets's play guess game",
        'attempts': 0,
        'target_number': random.randint(state['lower_bound'], state['upper_bound']),
        'guesses' : [],
        'lower_bound' : state['lower_bound'] or 0,
        'upper_bound' : state['upper_bound'] or 20,
        'hint': ''

    }

def guess_node(state: AgentState) -> dict:

    print("Making a guess...")


    if not state['hint']:
        guess = random.randint(state['lower_bound'], state['upper_bound'])
    elif state['hint'] == 'higher':
        guess = random.randint(state['guesses'][-1] + 1, state['upper_bound'])
    else:
        guess = random.randint(state['lower_bound'], state['guesses'][-1])
    
    new_guesses = state["guesses"] + [guess]

    print(f"Guess #{state['attempts'] + 1}: {guess}")

    return {
        "guesses": new_guesses,
        "attempts": state["attempts"] + 1,
    }

def guess_router(state: AgentState) -> str:

    print("Routing based on the last guess...")

    last_guess = state['guesses'][-1]

    if state['attempts'] >= 7:
        print("Maximum attempts reached.")
        return 'end'
    
    if last_guess == state['target_number']:
        print(f"Congratulations {state['player_name']}! You've guessed the correct number {state['target_number']} in {state['attempts']} attempts.")
        return 'end'
    

    return 'continue'

def hint_node(state: AgentState) -> dict:
    
    last_guess = state["guesses"][-1]

    if last_guess < state["target_number"]:
        print("The target number is higher.")
        hint = "higher"
    elif last_guess > state["target_number"]:
        print("The target number is lower.")
        hint = "lower"
    else:
        print("Correct guess!")
        hint = "correct"

    return {"hint": hint}


graph = StateGraph(AgentState)

graph.add_node('setup', set_up)
graph.add_node('guess', guess_node)
graph.add_node('hint', hint_node)

graph.add_edge(START, 'setup')
graph.add_edge('setup', 'guess')
graph.add_conditional_edges('guess', guess_router, {
    'continue': 'hint',
    'end': END
})

graph.add_edge("hint", "guess")

app = graph.compile()

result = app.invoke({
    "player_name": "Anirvan",
    "lower_bound": 0,
    "upper_bound": 20,
    "guesses": [],
    "attempts": 0,
    "hint": "",
    "target_number": 0 
})

print(result)

app.get_graph().draw_mermaid_png()





    
    

    

    