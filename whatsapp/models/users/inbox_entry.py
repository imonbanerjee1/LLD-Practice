from datetime import datetime
from typing import Optional

class InboxEntry:
    def __init__(self):
        self.chat_id: int = None
        self.unread_count: int = 0
        self.last_message_id: Optional[int] = None
        self.last_message_preview: Optional[str] = None
        self.last_message_timestamp: Optional[datetime] = None
        self.last_read_message_id: Optional[int] = None
        self.is_pinned: bool = False
        self.is_archived: bool = False
        self.is_muted: bool = False
        self.muted_until: Optional[datetime] = None
        self.updated_at: datetime = None

