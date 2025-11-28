from datetime import datetime, timedelta
from models.messages.message import Message
from models.messages.message_meta import MessageMeta

class DisappearingMessageService:
    def apply_disappearing_rules(self, message: Message, chat):
        if chat.disappearing_config is None:
            return
        
        if not chat.disappearing_config.is_enabled:
            return
        
        if message.message_meta is None:
            message.message_meta = MessageMeta()
        
        if chat.disappearing_config.TTL == 0:
            message.message_meta.is_disappearing = False
            message.message_meta.disappears_at = None
        else:
            message.message_meta.is_disappearing = True
            message.message_meta.disappears_at = datetime.now() + timedelta(seconds=chat.disappearing_config.TTL)
    
    def sweep_expired_messages(self):
        pass
