from datetime import datetime
from enum import Enum
from typing import Optional

class ChatMemberRole(Enum):
    ADMIN = "ADMIN"
    MEMBER = "MEMBER"
    OWNER = "OWNER"

class ChatMember:
    def __init__(self):
        self.chat_id = None
        self.user_id = None
        self.role = None
        self.joined_at = None
        self.last_read_msg_id = None
        self.muted_until: Optional[datetime] = None
        self.is_active = True

