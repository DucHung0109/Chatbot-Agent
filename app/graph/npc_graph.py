from langgraph.graph import START, END, StateGraph

from langgraph.checkpoint.memory import MemorySaver
from graph.state import NPCState
from nodes.npc_node import npc_node
from nodes.memory_node import load_memory
from nodes.supervisor_node import supervisor_node
from nodes.load_hint_node import load_hint
from nodes.update_conversation_node import update_conversation
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer

serializer = JsonPlusSerializer(
    allowed_msgpack_modules=[
        ("memory.models", "Memory"),
        ("memory.models", "MemoryUpdateEvent"),
    ]
)


memory = MemorySaver(serde=serializer)


workflow = StateGraph(NPCState)

workflow.add_node(
    "load_memory",
    load_memory,
)

workflow.add_node(
    "load_hint",
    load_hint
)

workflow.add_node(
    "update_conversation",
    update_conversation
)

workflow.add_node(
    "npc",
    npc_node,
)

workflow.add_node(
    "supervisor",
    supervisor_node
)


workflow.add_edge(
    START,
    "load_memory",
)

workflow.add_edge(
    "load_memory",
    "load_hint",
)

workflow.add_edge(
    "load_hint",
    "update_conversation"
)

workflow.add_edge(
    "update_conversation",
    "supervisor"
)

workflow.add_edge(
    "supervisor",
    "npc",
)

workflow.add_edge(
    "npc",
    END,
)

graph = workflow.compile(
    checkpointer=memory
)