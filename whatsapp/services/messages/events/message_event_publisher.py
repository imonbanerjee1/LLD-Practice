from abc import ABC, abstractmethod

class MessageCreatedEvent:
    def __init__(self, message, chat):
        self.message = message
        self.chat = chat

class EventListener(ABC):
    @abstractmethod
    def handle(self, event):
        pass

class MessageEventPublisher:
    _listeners = []
    
    @classmethod
    def subscribe(cls, listener: EventListener):
        cls._listeners.append(listener)
    
    @classmethod
    def publish(cls, event: MessageCreatedEvent):
        for listener in cls._listeners:
            listener.handle(event)




