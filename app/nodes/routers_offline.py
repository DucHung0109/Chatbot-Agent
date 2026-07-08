from offline_graph.offline_state import OfflineState

def route(state: OfflineState):

    decision = state["memory_update_event"].supervisor_decision

    routes = []

    if decision.get("need_summary", False):
        routes.append("update_info")

    if decision.get("need_hint", False):
        routes.append("generate_hint")

    if not routes:
        return "__end__"

    return routes