"""Matriz declarativa de conectividad mínima entre componentes."""
def review(expected,observed):
    return {"missing":sorted(set(expected)-set(observed)),"unexpected":sorted(set(observed)-set(expected))}
