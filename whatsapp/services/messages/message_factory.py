from models.messages.message import Message, ContentType

class MessageFactory:
    @staticmethod
    def create_text_message(chat_id, sender_id, content):
        message = Message()
        message.chat_id = chat_id
        message.sender_id = sender_id
        message.content_type = ContentType.TEXT
        message.content = content
        return message
    
    @staticmethod
    def create_media_message(chat_id, sender_id, content, media_id, content_type=ContentType.IMAGE):
        message = Message()
        message.chat_id = chat_id
        message.sender_id = sender_id
        message.content_type = content_type
        message.content = content
        message.media_id = media_id
        return message
    
    @staticmethod
    def create_reply_message(chat_id, sender_id, content, reply_to_message_id):
        message = Message()
        message.chat_id = chat_id
        message.sender_id = sender_id
        message.content = content
        message.content_type = ContentType.TEXT
        message.reply_to_message_id = reply_to_message_id
        return message
    
    @staticmethod
    def create_forwarded_message(chat_id, sender_id, original_message):
        message = Message()
        message.chat_id = chat_id
        message.sender_id = sender_id
        message.content = original_message.content
        message.content_type = original_message.content_type
        message.media_id = original_message.media_id
        message.reply_to_message_id = original_message.message_id
        return message




