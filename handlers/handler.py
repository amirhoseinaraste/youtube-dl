# import from packages
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
  
# import from files
from link.link_handler import LinkHandler
from user.user_service import UserService
from datetime import datetime

# init Handler
class Handlers:
    def __init__(self, DB, Queue, BOT):
        # main router
        self.router = Router()

        # init all handlers
        self.link_handler = LinkHandler(DB, Queue, BOT) 

        self.router.include_router(self.link_handler.router)

        

        # add on router

        # init services
        self.user_serviecs = UserService(DB)

        
        # start command
        @self.router.message(Command('start'))
        async def start(message: Message):

            # find user 
            find_user = self.user_serviecs.get_user_by_id(message.from_user.id)
            if find_user == None:
                # user model 
                uesr = {
                    'first_name': message.from_user.first_name,
                    'last_name' : message.from_user.last_name,
                    'telegram_id': message.from_user.id,
                    'created_at' : datetime.now().isoformat(),
                    'link_timestamps': []

                }

                self.user_serviecs.create_user(uesr)
                await message.answer('خوش آمدید')