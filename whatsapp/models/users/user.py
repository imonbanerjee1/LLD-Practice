from typing import List, Optional
from models.users.user_meta import UserMeta
from models.users.user_settings import UserSettings
from models.users.user_privacy import UserPrivacy
from models.users.user_presence import UserPresence
from models.contacts.contact import Contact
from models.users.inbox import Inbox

class User:
    def __init__(self):
        self.user_id = None
        self.ph_no = None
        self.user_meta: Optional[UserMeta] = None
        self.user_settings: Optional[UserSettings] = None
        self.user_privacy: Optional[UserPrivacy] = None
        self.user_presence: Optional[UserPresence] = None
        self.contacts: List[Contact] = []
        self.inbox: Optional[Inbox] = None

