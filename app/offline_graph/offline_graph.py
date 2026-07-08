from langgraph.graph import START, END, StateGraph

from langgraph.checkpoint.memory import MemorySaver
from offline_graph.offline_state import OfflineState

from nodes.update_infor_node import update_info
from nodes.persist_node import persist_memory
from nodes.generate_hint_node import generate_hint
from nodes.routers_offline import route
from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer

serializer = JsonPlusSerializer(
    allowed_msgpack_modules=[
        ("memory.models", "Memory"),
        ("memory.models", "MemoryUpdateEvent"),
    ]
)


memory = MemorySaver(serde=serializer)


workflow = StateGraph(OfflineState)
workflow.add_node("router", route)
workflow.add_node(
    "update_info",
    update_info,
)

workflow.add_node(
    "persist_memory",
    persist_memory,
)

workflow.add_node(
    "generate_hint",
    generate_hint
)

workflow.add_conditional_edges(
    START,
    route,
    {
        "update_info": "update_info",
        "generate_hint": "generate_hint",
        "__end__": END,
    },
)


workflow.add_edge(
    "update_info",
    "persist_memory",
)

workflow.add_edge(
    "persist_memory",
    "generate_hint"
)

workflow.add_edge(
    "generate_hint",
    END,
)

workflow.add_edge(
    "generate_hint",
    END
)

offline_graph = workflow.compile(
    checkpointer=memory
)