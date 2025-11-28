from typing import List, Optional
from datetime import datetime
from models.messages.message import Message
from models.chats.chat import Chat
from .message_factory import MessageFactory
from .events.message_event_publisher import MessageEventPublisher, MessageCreatedEvent

class MessageService:
    def send_msg(self, cid: int, sender: int, content: str, media: Optional[int] = None) -> Message:
        if media:
            message = MessageFactory.create_media_message(cid, sender, content, media)
        else:
            message = MessageFactory.create_text_message(cid, sender, content)
        
        chat = Chat()
        chat.chat_id = cid
        
        event = MessageCreatedEvent(message, chat)
        MessageEventPublisher.publish(event)
        
        return message
    
    def reply_to_msg(self, mid: int, sid: int, content: str, cid: int) -> Message:
        message = MessageFactory.create_reply_message(cid, sid, content, mid)
        return message
    
    def fwd_msg(self, msg_id: int, cid: int, sender_id: int) -> Message:
        original_message = Message()
        original_message.message_id = msg_id
        
        forwarded_message = MessageFactory.create_forwarded_message(cid, sender_id, original_message)
        return forwarded_message
    
    def edit_message(self, mid: int, content: str) -> Message:
        message = Message()
        message.message_id = mid
        message.content = content
        if message.message_meta is None:
            from models.messages.message_meta import MessageMeta
            message.message_meta = MessageMeta()
        message.message_meta.edited_at = datetime.now()
        return message
    
    def delete_msg(self, mid: int, scope: str):
        message = Message()
        message.message_id = mid
        if message.message_meta is None:
            from models.messages.message_meta import MessageMeta
            message.message_meta = MessageMeta()
        
        if scope == "for_everyone":
            message.message_meta.deleted_for_everyone = True
        elif scope == "for_me":
            pass
    
    def list_chat_messages(self, cid: int) -> List[Message]:
        return []
    
    def set_disappearance(self, cid: int, mid: int):
        message = Message()
        message.message_id = mid
        message.chat_id = cid
        if message.message_meta is None:
            from models.messages.message_meta import MessageMeta
            message.message_meta = MessageMeta()
        message.message_meta.is_disappearing = True

