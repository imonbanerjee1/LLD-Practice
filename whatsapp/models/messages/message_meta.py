from datetime import datetime
from typing import Dict

class MessageMeta:
    def __init__(self):
        self.is_disappearing = False
        self.disappears_at = None
        self.created_at = None
        self.edited_at = None
        self.deleted_for_everyone = False
        self.starred = False
        self.reactions_map: Dict[int, str] = {}




