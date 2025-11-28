from datetime import datetime, timedelta
from typing import Optional
from models.chats.chat_settings import ChatSettings
from models.notifications.notification_settings import NotificationSettings, NotificationCategory

class ChatSettingsService:
    def mute_chat_flag(self, uid: int, cid: int, duration: Optional[int] = None):
        settings = ChatSettings()
        settings.user_id = uid
        settings.chat_id = cid
        if settings.notification_settings is None:
            settings.notification_settings = NotificationSettings()
        settings.notification_settings.is_muted = True
        if duration:
            settings.notification_settings.muted_till = datetime.now() + timedelta(seconds=duration)
    
    def archive_chat_flag(self, uid: int, cid: int):
        settings = ChatSettings()
        settings.user_id = uid
        settings.chat_id = cid
        settings.archived = True
    
    def pin_chat(self, uid: int, cid: int):
        settings = ChatSettings()
        settings.user_id = uid
        settings.chat_id = cid
        settings.is_pinned = True
    
    def update_noti_settings(self, uid: int, cid: int, category: NotificationCategory, is_muted: bool):
        settings = ChatSettings()
        settings.user_id = uid
        settings.chat_id = cid
        if settings.notification_settings is None:
            settings.notification_settings = NotificationSettings()
        settings.notification_settings.notification_category = category
        settings.notification_settings.is_muted = is_muted

