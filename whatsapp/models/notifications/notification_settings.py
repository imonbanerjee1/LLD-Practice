from datetime import datetime
from typing import Optional
from enum import Enum

class NotificationCategory(Enum):
    ALL = "ALL"
    MENTIONS = "MENTIONS"
    NONE = "NONE"

class NotificationSettings:
    def __init__(self):
        self.notification_category = None
        self.is_muted = False
        self.muted_till: Optional[datetime] = None




