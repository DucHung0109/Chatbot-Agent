from utils.eventBus import event_bus
from offline_graph.offline_graph import offline_graph

class OfflineWorker:

    def start(self):
        
        while True:
            
            event = event_bus.consume()

            offline_graph.invoke({
                "memory_update_event": event
            },
            config={
                "configurable": {
                    "thread_id": event.session_id
                }
            })

            event_bus.queue.task_done()