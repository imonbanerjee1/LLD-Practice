from datetime import datetime
from enum import Enum
from typing import Optional, List, Dict
from .chat_meta import ChatMeta
from .chat_settings import ChatSettings
from .disappearing_config import DisappearingConfig
from .chat_member import ChatMember

class ChatType(Enum):
    PRIVATE = "PRIVATE"
    GROUP = "GROUP"

class Chat:
    def __init__(self):
        self.chat_id = None
        self.chat_type = None
        self.chat_meta: Optional[ChatMeta] = None
        self.chat_settings: Dict[int, ChatSettings] = {}
        self.disappearing_config: Optional[DisappearingConfig] = None
        self.created_at = None
        self.updated_at = None

class PrivateChat(Chat):
    def __init__(self):
        super().__init__()
        self.chat_type = ChatType.PRIVATE
        self.user_a_id = None
        self.user_b_id = None

class GroupChat(Chat):
    def __init__(self):
        super().__init__()
        self.chat_type = ChatType.GROUP
        self.created_by = None
        self.chat_members: List[ChatMember] = []
        self.admin_ids: List[int] = []

