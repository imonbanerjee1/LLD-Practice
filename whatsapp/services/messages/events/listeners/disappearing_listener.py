from services.messages.events.message_event_publisher import EventListener
from services.disappearing_message_service import DisappearingMessageService

class DisappearingListener(EventListener):
    def handle(self, event):
        disappearing_service = DisappearingMessageService()
        disappearing_service.apply_disappearing_rules(event.message, event.chat)




