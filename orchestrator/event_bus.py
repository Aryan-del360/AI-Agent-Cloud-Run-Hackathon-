class EventBus:
    def __init__(self):
        self.subscribers = {}

    def subscribe(self, event_type, callback):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(callback)
        print(f"Subscribed to event '{event_type}': {callback.__name__}")

    def publish(self, event_type, data=None):
        print(f"Publishing event '{event_type}' with data: {data}")
        if event_type in self.subscribers:
            for callback in self.subscribers[event_type]:
                callback(data)
