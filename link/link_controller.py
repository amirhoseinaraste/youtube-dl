# import from files
from link.link_service import LinkService
from downloader.instagram_downloader import Downloader
from DB.database import DB
from model.content import Content
from Queue.producer import QueueProducer
from user.user_service import UserService

# import from packages
from aiogram.types import Message
from datetime import datetime, timedelta
from json import dumps
from bson import ObjectId
from aiogram.types import FSInputFile, InputMediaVideo, InputMediaPhoto
from utils.logger import setup_logger
logger = setup_logger('link_controller')


class LinkController:
    def __init__(self, DB, Queue: QueueProducer):
        self.service = LinkService(DB)
        self.user_service = UserService(DB)
        self.downloader = Downloader(DB)
        self.queue_producer = Queue

    async def add_content_contoler(self, msg: Message, type):
        try:
            # check rate limit
            now = datetime.now()
            user = self.user_service.get_user_by_id(msg.from_user.id)
            if not user:
                raise Exception('شما هنوز عضو بات ما نشدید, لطفا برای شروع و ثبت نام بر روی /start ضربه بزنید.')

            link_times = user['link_timestamps'] or []


            link_times = [t if isinstance(t, datetime) else datetime.fromisoformat(t) for t in link_times]

            if link_times and (now - max(link_times)) > timedelta(minutes=1):
                link_times = []

            link_times = [t for t in link_times if now - t < timedelta(minutes=1)]

            if len(link_times) >= 3:
                    wait_time = 60 - int((now - min(link_times)).total_seconds())
                    await msg.answer(f"⛔ شما در هر یک دقیقه فقط می‌تونید ۳ لینک ارسال کنید.\nلطفاً {wait_time} ثانیه صبر کنید.")
                    return
            
            link_times.append(now)
            
            self.user_service.update_user({'link_timestamps': link_times, 'last_activity': datetime.now()}, ObjectId(user['_id']))
            
            # check db and find content
            founded_content = self.service.get_content("link", msg.text)
            
            
            if founded_content and founded_content['state']== 'downloaded':
                print(founded_content)
                await self.archive(founded_content, msg)
                return
            # add to db
            if type == "Avatar":
                username = msg.text.split('@')[1]
                link_avatar = f"https://instagram.com/{username}/avatar"
                content: Content =  {
                        "message_id": str(msg.message_id),
                        "link": link_avatar,
                        "type":  type,
                        "path": '',
                        "state": 'pending',
                        "sender" :  msg.from_user.id,
                        "created_at" : datetime.now().isoformat()
                }
                self.service.create_content(content)
                return content
            content: Content =  {
                "message_id": str(msg.message_id),
                "link": msg.text,
                "type":  type,
                "state": 'pending',
                "sender" :  msg.from_user.id,
                "created_at" : datetime.now().isoformat()
            }
            self.service.create_content(content)

            return content
        except Exception as e:
            await msg.answer(str(e))

    # send to queue controller 
    async def send_queue(self, content):
            content_id = content['_id']
            message = dumps(str(content_id))
            self.queue_producer.push_queue('content' ,message)


    async def download_content_controller(self, msg: Message, type):
            content = await self.add_content_contoler(msg, type)
            if content:
                await msg.answer(f'Downloading {type}')
                await self.send_queue(content)
    async def archive(self, content, msg: Message):
            if not content['archive']:
                print(content['_id'])
                self.service.delete_content(content['_id'])
                await msg.answer('لطفا مجددا لینک محتوا را ارسال کنید...')
                return
            
            archive_data = content['archive']
            response = []
            caption = content['caption']
            for data in archive_data:
                if data['type'] == 'photo':
                      media = InputMediaPhoto(media=data['file_id'], caption=caption)
                      response.append(media)
                if data['type'] == 'video':
                      media = InputMediaVideo(media=data['file_id'],caption=caption)
                      response.append(media)
            await msg.bot.send_media_group(chat_id=msg.from_user.id, media= response)
            #send_from_archive = await msg.bot.forward_messages(msg.from_user.id, from_chat_id='@rapking_archive1', message_ids=archive_id, protect_content=True)
            return




