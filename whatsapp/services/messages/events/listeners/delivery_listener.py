from services.messages.events.message_event_publisher import EventListener
from services.messages.delivery_service import DeliveryService

class DeliveryListener(EventListener):
    def handle(self, event):
        delivery_service = DeliveryService()
        delivery_service.create_deliveries_for_message(event.message)




