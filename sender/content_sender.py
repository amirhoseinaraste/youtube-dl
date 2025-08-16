from bot import TelBot
from DB.database import DB
from link.link_service import LinkService
from bson import ObjectId
from aiogram.types import FSInputFile, InputMediaVideo, InputMediaPhoto
from downloader.youtube_downloader import Downloader
from utils.get_env import get_env
from utils.logger import setup_logger

from aiogram.types import InputMediaAudio, FSInputFile

logger = setup_logger('sender')

class Sender:
    ARCHIVE = get_env('CHANNEL_ARCHIVE_ID_TEST')
    def __init__(self, Bot: TelBot, DB: DB):
        self.update = Bot

        self.link_service = LinkService(DB)
        self.downloader =  Downloader(DB)


    async def send_content(self, id):

        try:
            # take content from data base
            content = self.link_service.get_content('_id', ObjectId(id))

            # take caption of post
            
            caption = self.downloader.get_caption(id)

            # if content exist 
            files = content['path']
            logger.info(f"📂 Files to send: {files}")

            # send file
            post = []
            for idx , file in enumerate(files):
                caption_to_use = caption if idx == 0 else None
                if file.endswith(".mp4"):
                    video = FSInputFile(file)
                    media = InputMediaVideo(media= video, caption= caption_to_use)
                    post.append(media)

                elif file.endswith(".jpg") or file.endswith(".webp"):
                    photo = FSInputFile(file)
                    media = InputMediaPhoto(media= photo, caption = caption_to_use)
                    post.append(media)
                elif file.endswith(".mp3"):
                    audio = FSInputFile(file)
                    media = InputMediaAudio(media= audio, caption= caption_to_use)
                    post.append(media)  

            for i in range(0, len(post), 10):
                media_group = post[i:i + 10]

                await self.update.send_media_group(chat_id=content['sender'], media=media_group)

                archive_messages = await self.update.send_media_group(chat_id='@rapking_archive1', media=media_group)


                archive_schema = []
                for msg in archive_messages:
                    if msg.photo:
                        data = msg.photo[-1] 
                        archive_schema.append({
                            'message_id': msg.message_id,
                            'file_id': data.file_id,
                            'file_unique_id': data.file_unique_id,
                            'type': 'photo'
                        })
                    elif msg.video:
                        data = msg.video
                        archive_schema.append({
                            'message_id': msg.message_id,
                            'file_id': data.file_id,
                            'file_unique_id': data.file_unique_id,
                            'type': 'video'
                        })
                    elif msg.audio:
                        data = msg.audio
                        archive_schema.append({
                            'message_id': msg.message_id,
                            'file_id': data.file_id,
                            'file_unique_id': data.file_unique_id,
                            'type': 'audio'
                        })
                
                self.link_service.update_content({'archive':archive_schema, 'caption': caption, 'state': 'downloaded'}, ObjectId(id))

        except Exception as e :
            print(e)
        
    async def send_error(self, id):
        # take content from data base
        content = self.link_service.get_content('_id', ObjectId(id))

        if content:
            await self.update.send_message(content['sender'], 'این محتوا در حال حاضر قابل دانلود نیست، لطفا بعدا تلاش کنید')
            self.link_service.delete_content(id)