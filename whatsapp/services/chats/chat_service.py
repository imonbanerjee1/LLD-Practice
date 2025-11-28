from typing import List
from models.chats.chat import Chat, ChatType
from models.chats.chat_meta import ChatMeta
from models.chats.disappearing_config import DisappearingConfig
from .chat_factory import ChatFactory

class ChatService:
    def create_chat(self, chat_type: ChatType, creator: int, members: List[int]) -> Chat:
        meta = ChatMeta()
        meta.created_by = creator
        return ChatFactory.create(chat_type, creator, members, meta)
    
    def get_chat(self, chat_id: int) -> Chat:
        chat = Chat()
        chat.chat_id = chat_id
        return chat
    
    def list_chats(self, user_id: int) -> List[Chat]:
        return []
    
    def update_chat_meta(self, chat_id: int, meta: ChatMeta):
        chat = Chat()
        chat.chat_id = chat_id
        chat.chat_meta = meta
    
    def update_disappearance_settings(self, chat_id: int, config: DisappearingConfig):
        chat = Chat()
        chat.chat_id = chat_id
        chat.disappearing_config = config
    
    def get_chat_media(self, chat_id: int) -> List[int]:
        return []

