from datetime import datetime
from typing import List
from models.messages.message import Message
from models.messages.message_delivery import MessageDelivery, DeliveryStatus
from models.chats.chat import Chat, PrivateChat, GroupChat

class DeliveryService:
    def create_deliveries_for_message(self, message: Message):
        chat = Chat()
        chat.chat_id = message.chat_id
        
        recipient_ids = self._get_recipients(chat, message.sender_id)
        
        for recipient_id in recipient_ids:
            delivery = MessageDelivery()
            delivery.message_id = message.message_id
            delivery.receiver_id = recipient_id
            delivery.status = DeliveryStatus.SENT
    
    def mark_delivered(self, mid: int, uid: int):
        delivery = MessageDelivery()
        delivery.message_id = mid
        delivery.receiver_id = uid
        delivery.status = DeliveryStatus.DELIVERED
        delivery.delivered_at = datetime.now()
    
    def mark_read(self, mid: int, uid: int):
        delivery = MessageDelivery()
        delivery.message_id = mid
        delivery.receiver_id = uid
        delivery.status = DeliveryStatus.READ
        delivery.read_at = datetime.now()
    
    def mark_delivered(self, mid: int, uid: int):
        delivery = MessageDelivery()
        delivery.message_id = mid
        delivery.receiver_id = uid
        delivery.status = DeliveryStatus.DELIVERED
        delivery.delivered_at = datetime.now()
    
    def get_delivery_status(self, mid: int) -> List[MessageDelivery]:
        return []
    
    def get_read_receipts(self, cid: int, mid: int) -> List[MessageDelivery]:
        return []
    
    def _get_recipients(self, chat: Chat, sender_id: int) -> List[int]:
        if isinstance(chat, PrivateChat):
            other_user_id = chat.user_b_id if chat.user_a_id == sender_id else chat.user_a_id
            return [other_user_id]
        elif isinstance(chat, GroupChat):
            return []
        return []

