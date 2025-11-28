from datetime import datetime
from typing import List
from models.users.block_relation import BlockRelation
from models.contacts.contact import Contact
from models.users.user import User

class UserRelationshipService:
    def sync_contacts(self, owner_id: int, phone_numbers: List[str]):
        for phone_number in phone_numbers:
            user = User()
            user.ph_no = phone_number
            
            contact = Contact()
            contact.owner_id = owner_id
            contact.ph_no = phone_number
            contact.whatsapp_user_id = user.user_id
            contact.name = user.user_meta.name if user.user_meta else None
    
    def block_user(self, blocker_id: int, blocked_id: int):
        if blocker_id == blocked_id:
            raise ValueError("Cannot block yourself")
        
        block_relation = BlockRelation()
        block_relation.blocker_id = blocker_id
        block_relation.blocked_id = blocked_id
        block_relation.blocked_at = datetime.now()
    
    def unblock_user(self, blocker_id: int, blocked_id: int):
        pass
    
    def get_blocked_users(self, user_id: int) -> List[BlockRelation]:
        return []
    
    def get_blockers_of(self, user_id: int) -> List[BlockRelation]:
        return []

