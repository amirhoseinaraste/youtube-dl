# import from files
from link.link_controller import LinkController
from validation.instagram_link_validataion import  instagram_link_validator
from channel.channel_controller import Channel_Controller
# import from packages
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

class LinkHandler:
    PATTERN = [      
            r"instagram\.com/p/([A-Za-z0-9-_]+)/?",
            r"instagram\.com/p/([A-Za-z0-9-_]+)/?.*",
            r"^@([a-zA-Z0-9_\.]+)$",
            r"(https?:\/\/)?(www\.)?(instagram\.com\/(reel)\/[a-zA-Z0-9-_]+)",
            r"(https?:\/\/)?(www\.)?(instagram\.com\/stories\/highlights\/[0-9]+\/)",
            r"(https?:\/\/)?(www\.)?(instagram\.com\/stories\/[a-zA-Z0-9-_]+)",
            r"^https:\/\/www\.instagram\.com\/s\/([A-Za-z0-9_=]+)\?story_media_id=[A-Za-z0-9_]+&igsh=[A-Za-z0-9_=]+$",
            r"^https:\/\/www\.instagram\.com\/stories\/([A-Za-z0-9_]+)\/([0-9]+)\?utm_source=ig_story_item_share&igsh=[A-Za-z0-9_=]+$"
            r"https:\/\/www\.instagram\.com\/p\/[a-zA-Z0-9-_]+\/?.*",
            r"^https:\/\/www\.instagram\.com\/p\/([A-Za-z0-9_-]+)\/\?igsh=[A-Za-z0-9_=]+$",
            r"https:\/\/www\.instagram\.com\/p\/[a-zA-Z0-9-_]+\/\?([a-zA-Z0-9-_]+=[a-zA-Z0-9-_]+&?)*$"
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
                type_link = instagram_link_validator(message.text)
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