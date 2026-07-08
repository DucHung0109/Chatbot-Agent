from graph.state import NPCState
import yaml
import os
from dotenv import load_dotenv
load_dotenv()

UPDATE_INTERVAL = int(os.getenv("UPDATE_INTERVAL"))

def update_conversation(state: NPCState):
    messages = state["messages"]

    max_messages = 2 * UPDATE_INTERVAL + 1

    if len(messages) > max_messages:
        state["messages"] = messages[-max_messages:]

    return state