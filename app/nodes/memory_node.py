from graph.state import NPCState
from memory.models import Memory
import yaml
import os
from dotenv import load_dotenv
load_dotenv()

MEMORY_PATH = os.getenv("memory")

def load_memory(state: NPCState):
    session_id = state["session_id"]
    # Load facts, relationships, and summary from files based on session_id
    memory_file = f"{MEMORY_PATH}/{session_id}/memory.yaml"
    
    try:
        with open(memory_file, 'r') as f:
            data = yaml.safe_load(f)
            memory = Memory(**data)
    except FileNotFoundError:
        memory =  Memory(
                    version=0,
                    facts={},
                    summary=[],
                    relationships={}
                )
        
    print(memory)

    return {
        "memory": memory
    }