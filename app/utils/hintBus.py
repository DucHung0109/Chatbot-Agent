from queue import Queue

class HintBus:

    def __init__(self):

        self.queue = Queue()

    def publish(self, hint):

        self.queue.put(hint)

    def consume(self):

        if self.queue.empty():
            return ""

        return self.queue.get()
    
hint_bus = HintBus()