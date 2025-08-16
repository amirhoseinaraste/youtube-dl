# import from files
from link.link_controller import LinkController
from validation.instagram_link_validataion import  youtube_link_validator
from channel.channel_controller import Channel_Controller
# import from packages
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from utils.logger import setup_logger

logger = setup_logger('link_handler')

class LinkHandler:
    PATTERN = [      
            # پترن‌های زیر برای شناسایی لینک‌های یوتیوب شورت و یوتیوب موزیک هستند
            r"(https?:\/\/)?(www\.)?(youtube\.com\/shorts\/[a-zA-Z0-9_-]+)",
            r"(https?:\/\/)?(www\.)?(youtu\.be\/[a-zA-Z0-9_-]+)",
            r"(https?:\/\/)?(music\.youtube\.com\/watch\?v=[a-zA-Z0-9_-]+)",
            r"(https?:\/\/)?(www\.)?(youtube\.com\/watch\?v=[a-zA-Z0-9_-]+)&list=RD[a-zA-Z0-9_-]+",  # پلی‌لیست موزیک
            r"(https?:\/\/)?(www\.)?(youtube\.com\/playlist\?list=[a-zA-Z0-9_-]+)",  # پلی‌لیست موزیک

        ]
    def __init__(self, DB, Queue, BOT):

        # main router
        self.router = Router()

        # init link controller'
        self.controller = LinkController(DB, Queue)
        self.channel_controller = Channel_Controller(DB,BOT)
        
        # handel all instagram content
        combined_pattern = '|'.join(f'(?:{p})' for p in self.PATTERN)
        @self.router.message(F.text.regexp(combined_pattern))
        async def link_handler(message: Message):
            
            # check memebership
            channel = await self.channel_controller.is_member(message.from_user.id, message)
            if channel == True:
                # validation link
                type_link = youtube_link_validator(message.text)
                logger.info(type_link)
                if type_link == False: 
                    await message.answer('لینک ارسالی نا معتبر است یا به هر دلیلی قابل پاسخگویی نیست!')
                    return
                await self.controller.download_content_controller(message, type_link)

        @self.router.callback_query(F.data == 'check_membership')
        async def membership_handler(cb: CallbackQuery):
            # check memebership
            channel = await self.channel_controller.is_member(cb.from_user.id, cb.message)
            if channel == True:
                await cb.message.answer(text='عضویت شما ثبت شد✅')
                return

            
            # switcher map type controller method
            # switcher = {
            #     'Reel': self.controller.reel_controller,
            #     'Story': self.controller.post_controller,
            #     'Post': self.controller.slider_controller,
            #     'Avatar': self.controller.avatar_controller
            # }
            
            #controller = switcher[type_link]
            # if controller:
            #     await controller(message, type_link)
            # else:
            #     await message.answer('نوع لینک شناخته نشد یا پشتیبانی نمی‌شود.')