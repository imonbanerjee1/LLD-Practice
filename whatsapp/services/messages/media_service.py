from models.messages.media import Media

class MediaService:
    def upload_media(self, file_url: str, media_type: str) -> Media:
        media = Media()
        media.file_url = file_url
        media.media_type = media_type
        return media
    
    def delete_media(self, media_id: int):
        pass

