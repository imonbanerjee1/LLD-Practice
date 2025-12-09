from datetime import datetime
from typing import List, Optional
from .inbox_entry import InboxEntry

class Inbox:
    def __init__(self):
        self.user_id: int = None
        self.entries: List[InboxEntry] = []
    
    def get_entry(self, chat_id: int) -> Optional[InboxEntry]:
        for entry in self.entries:
            if entry.chat_id == chat_id:
                return entry
        return None
    
    def add_entry(self, entry: InboxEntry):
        if self.get_entry(entry.chat_id) is None:
            self.entries.append(entry)
    
    def remove_entry(self, chat_id: int):
        self.entries = [e for e in self.entries if e.chat_id != chat_id]
    
    def get_pinned_chats(self) -> List[InboxEntry]:
        return [e for e in self.entries if e.is_pinned and not e.is_archived]
    
    def get_archived_chats(self) -> List[InboxEntry]:
        return [e for e in self.entries if e.is_archived]
    
    def get_unread_count(self) -> int:
        return sum(e.unread_count for e in self.entries if not e.is_archived)
    
    def sort_entries(self):
        pinned = [e for e in self.entries if e.is_pinned and not e.is_archived]
        unpinned = [e for e in self.entries if not e.is_pinned and not e.is_archived]
        archived = [e for e in self.entries if e.is_archived]
        
        pinned.sort(key=lambda e: e.last_message_timestamp or datetime.min, reverse=True)
        unpinned.sort(key=lambda e: e.last_message_timestamp or datetime.min, reverse=True)
        archived.sort(key=lambda e: e.last_message_timestamp or datetime.min, reverse=True)
        
        self.entries = pinned + unpinned + archived

