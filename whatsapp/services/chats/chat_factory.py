from models.chats.chat import Chat, PrivateChat, GroupChat, ChatType
from models.chats.chat_member import ChatMember
from models.chats.chat_meta import ChatMeta

class ChatFactory:
    @staticmethod
    def create(chat_type, creator_id, members, meta=None, disappearing_config=None):
        if chat_type == ChatType.PRIVATE:
            chat = PrivateChat()
            chat.user_a_id = creator_id
            chat.user_b_id = members[0] if members else None
            chat.chat_type = ChatType.PRIVATE
        elif chat_type == ChatType.GROUP:
            chat = GroupChat()
            chat.created_by = creator_id
            chat.chat_members = [ChatMember() for _ in members]
            chat.chat_type = ChatType.GROUP
        else:
            raise ValueError("Invalid chat type")
        
        chat.chat_meta = meta or ChatMeta()
        chat.disappearing_config = disappearing_config
        return chat




