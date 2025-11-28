from enum import Enum

class PrivacyLevel(Enum):
    EVERYONE = "EVERYONE"
    CONTACTS = "CONTACTS"
    NOBODY = "NOBODY"

class UserPrivacy:
    def __init__(self):
        self.user_id = None
        self.last_seen_vis = None
        self.pfp_vis = None
        self.status_vis = None

