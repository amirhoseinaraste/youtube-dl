# import from packages
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
  
# import from files
from link.link_handler import LinkHandler
from user.user_service import UserService
from datetime import datetime
import requests
import json
from utils.logger import setup_logger
logger = setup_logger('Handler')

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
            logger.info(find_user)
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
            response = requests.get('https://ef3zmpqkbb47.contigolibre.com/api/text/start', verify=False)
            if response.status_code == 200 :
                text = response.json()
                logger.info(text) 
                await message.answer(str(text['data']))
            else:
                await message.answer('خوش آمدید')