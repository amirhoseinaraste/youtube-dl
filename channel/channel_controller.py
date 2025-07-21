# import from files
from DB.database import DB
from user.user_service import UserService
from channel.channel_service import Channel_Service


# import from packages
from aiogram import Bot
from aiogram.types import Message, ChatMember, InlineKeyboardMarkup, InlineKeyboardButton
from datetime import datetime, timedelta
from json import dumps
from bson import ObjectId
from aiogram.types import FSInputFile, InputMediaVideo, InputMediaPhoto



class Channel_Controller:
    def __init__(self, DB: DB, BOT: Bot):
        self.channel_service = Channel_Service(DB)
        self.bot = BOT


    async def is_member(self, user_id, msg: Message):
        try:
            channels = ['@softwarefactory_tel', "@testinstadlchannel"]
            unsub = []

            for channel in channels:
                member: ChatMember = await self.bot.get_chat_member(chat_id=channel, user_id=user_id)
                if member.status == 'left':
                    unsub.append(channel)
                

            if unsub :
                keyboard = InlineKeyboardMarkup(inline_keyboard=[
                    *[
                        [InlineKeyboardButton(text=f"عضویت در {ch}", url=f"https://t.me/{ch.lstrip('@')}")]
                        for ch in unsub
                    ],
                    [InlineKeyboardButton(text="تایید عضویت✅", callback_data="check_membership")]
                ])
                await msg.answer(text="⛔ برای استفاده از ربات باید در کانال‌های زیر عضو بشی:", reply_markup=keyboard)
                return False
            return True
        except Exception as e :
            print(e)
        


