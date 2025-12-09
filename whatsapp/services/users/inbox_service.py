from datetime import datetime
from typing import List, Optional
from models.users.inbox import Inbox
from models.users.inbox_entry import InboxEntry
from models.messages.message import Message

class InboxService:
    def __init__(self):
        pass
    
    def create_inbox(self, user_id: int) -> Inbox:
        inbox = Inbox()
        inbox.user_id = user_id
        return inbox
    
    def add_chat_to_inbox(self, inbox: Inbox, chat_id: int):
        if inbox.get_entry(chat_id) is not None:
            return
        
        entry = InboxEntry()
        entry.chat_id = chat_id
        entry.updated_at = datetime.now()
        inbox.add_entry(entry)
    
    def remove_chat_from_inbox(self, inbox: Inbox, chat_id: int):
        inbox.remove_entry(chat_id)
    
    def update_last_message(self, inbox: Inbox, chat_id: int, message: Message):
        entry = inbox.get_entry(chat_id)
        if entry is None:
            self.add_chat_to_inbox(inbox, chat_id)
            entry = inbox.get_entry(chat_id)
        
        entry.last_message_id = message.message_id
        entry.last_message_preview = self._get_message_preview(message)
        entry.last_message_timestamp = message.message_meta.created_at if message.message_meta else datetime.now()
        entry.updated_at = datetime.now()
        
        if message.sender_id != inbox.user_id:
            entry.unread_count += 1
        
        inbox.sort_entries()
    
    def mark_chat_as_read(self, inbox: Inbox, chat_id: int, last_read_message_id: int):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.last_read_message_id = last_read_message_id
            entry.unread_count = 0
            entry.updated_at = datetime.now()
    
    def increment_unread_count(self, inbox: Inbox, chat_id: int, count: int = 1):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.unread_count += count
            entry.updated_at = datetime.now()
    
    def pin_chat(self, inbox: Inbox, chat_id: int):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.is_pinned = True
            entry.updated_at = datetime.now()
            inbox.sort_entries()
    
    def unpin_chat(self, inbox: Inbox, chat_id: int):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.is_pinned = False
            entry.updated_at = datetime.now()
            inbox.sort_entries()
    
    def archive_chat(self, inbox: Inbox, chat_id: int):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.is_archived = True
            entry.updated_at = datetime.now()
            inbox.sort_entries()
    
    def unarchive_chat(self, inbox: Inbox, chat_id: int):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.is_archived = False
            entry.updated_at = datetime.now()
            inbox.sort_entries()
    
    def mute_chat(self, inbox: Inbox, chat_id: int, muted_until: Optional[datetime] = None):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.is_muted = True
            entry.muted_until = muted_until
            entry.updated_at = datetime.now()
    
    def unmute_chat(self, inbox: Inbox, chat_id: int):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.is_muted = False
            entry.muted_until = None
            entry.updated_at = datetime.now()
    
    def get_inbox_entries(self, inbox: Inbox, include_archived: bool = False) -> List[InboxEntry]:
        if include_archived:
            return inbox.entries
        return [e for e in inbox.entries if not e.is_archived]
    
    def get_unread_chats(self, inbox: Inbox) -> List[InboxEntry]:
        return [e for e in inbox.entries if e.unread_count > 0 and not e.is_archived]
    
    def sync_with_chat_settings(self, inbox: Inbox, chat_id: int, is_pinned: bool, is_archived: bool, is_muted: bool):
        entry = inbox.get_entry(chat_id)
        if entry:
            entry.is_pinned = is_pinned
            entry.is_archived = is_archived
            entry.is_muted = is_muted
            entry.updated_at = datetime.now()
            inbox.sort_entries()
    
    def _get_message_preview(self, message: Message) -> str:
        if message.content_type is None:
            return "Message"
        
        if message.content_type.value == "TEXT":
            return message.content[:50] if message.content else ""
        elif message.content_type.value in ["IMAGE", "VIDEO", "AUDIO", "DOCUMENT"]:
            return f"📎 {message.content_type.value}"
        elif message.content_type.value == "LOCATION":
            return "📍 Location"
        elif message.content_type.value == "CONTACT":
            return "👤 Contact"
        elif message.content_type.value == "STICKER":
            return "🎨 Sticker"
        return "Message"

