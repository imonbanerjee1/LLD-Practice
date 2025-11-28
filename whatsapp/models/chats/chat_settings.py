from typing import Optional
from models.notifications.notification_settings import NotificationSettings

class ChatSettings:
    def __init__(self):
        self.chat_id = None
        self.user_id = None
        self.notification_settings: Optional[NotificationSettings] = None
        self.is_pinned = False
        self.archived = False

