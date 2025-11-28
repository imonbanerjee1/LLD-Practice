from datetime import datetime
from typing import Optional

class UserPresence:
    def __init__(self):
        self.user_id = None
        self.is_online = False
        self.last_seen: Optional[datetime] = None
        self.typing_in_chat: Optional[int] = None

