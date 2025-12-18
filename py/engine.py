def soma(a, b):
    return a + b

def next_event(state):
    # exemplo tosco: sempre retorna o mesmo evento
    return {
        "type": "rest",
        "text": f"Você descansou. HP antes={state['hp']}",
        "options": ["Continuar"],
        "new_state": {"hp": min(state["hp"] + 5, state["hp_max"])}
    }
