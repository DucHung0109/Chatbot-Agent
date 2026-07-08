from utils.hintBus import hint_bus
from graph.state import NPCState

def load_hint(state: NPCState):

    hint = hint_bus.consume()

    return {
        "hint": hint or ""
    }