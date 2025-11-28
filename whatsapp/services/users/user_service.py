from models.users.user import User
from models.users.user_meta import UserMeta
from models.users.user_settings import UserSettings
from models.users.user_privacy import UserPrivacy
from models.users.user_presence import UserPresence

class UserService:
    def create_user(self, ph_no: str, name: str) -> User:
        user = User()
        user.ph_no = ph_no
        user.user_meta = UserMeta()
        user.user_meta.name = name
        user.user_settings = UserSettings()
        user.user_privacy = UserPrivacy()
        user.user_presence = UserPresence()
        return user
    
    def deactivate_user(self, user_id: int):
        user = User()
        user.user_id = user_id
        pass
    
    def update_user_meta(self, user_id: int, meta: UserMeta):
        user = User()
        user.user_id = user_id
        user.user_meta = meta
    
    def manage_privacy(self, user_id: int, privacy: UserPrivacy):
        user = User()
        user.user_id = user_id
        user.user_privacy = privacy
    
    def manage_settings(self, user_id: int, settings: UserSettings):
        user = User()
        user.user_id = user_id
        user.user_settings = settings
    
    def update_presence(self, user_id: int, presence: UserPresence):
        user = User()
        user.user_id = user_id
        user.user_presence = presence

