from typing import List
from models.chats.chat import GroupChat
from models.chats.chat_member import ChatMember, ChatMemberRole
from models.chats.chat_meta import ChatMeta

class GroupService:
    def add_member(self, admin: int, uid: int, cid: int):
        member = ChatMember()
        member.chat_id = cid
        member.user_id = uid
        member.role = ChatMemberRole.MEMBER
        member.joined_at = None
    
    def remove_member(self, aid: int, uid: int, cid: int):
        pass
    
    def promote_to_admin(self, aid: int, uid: int, cid: int):
        member = ChatMember()
        member.chat_id = cid
        member.user_id = uid
        member.role = ChatMemberRole.ADMIN
    
    def demote_from_admin(self, aid: int, uid: int, cid: int):
        member = ChatMember()
        member.chat_id = cid
        member.user_id = uid
        member.role = ChatMemberRole.MEMBER
    
    def get_group_info(self, cid: int) -> GroupChat:
        group = GroupChat()
        group.chat_id = cid
        return group
    
    def list_members(self, cid: int) -> List[ChatMember]:
        return []
    
    def generate_invite_link(self, aid: int, cid: int) -> str:
        return f"https://chat.whatsapp.com/invite/{cid}"

