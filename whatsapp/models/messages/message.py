from datetime import datetime
from enum import Enum
from typing import Optional
from .message_meta import MessageMeta

class ContentType(Enum):
    TEXT = "TEXT"
    IMAGE = "IMAGE"
    VIDEO = "VIDEO"
    AUDIO = "AUDIO"
    DOCUMENT = "DOCUMENT"
    LOCATION = "LOCATION"
    CONTACT = "CONTACT"
    STICKER = "STICKER"

class Message:
    def __init__(self):
        self.message_id = None
        self.chat_id = None
        self.sender_id = None
        self.content_type = None
        self.content = None
        self.media_id = None
        self.reply_to_message_id = None
        self.message_meta: Optional[MessageMeta] = None




