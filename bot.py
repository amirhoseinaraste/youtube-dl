# import package
from aiogram import Bot, Dispatcher
from aiogram.types import FSInputFile
from aiogram.fsm.storage.memory import MemoryStorage


# import files
from utils.get_env import get_env
from handlers.handler import Handlers
from DB.database import DB
from Queue.producer import QueueProducer
from utils.logger import setup_logger
logger = setup_logger('Bot')

# init bot
class TelBot:
    TOKEN = str(get_env('TEST_TOKEN'))
    WEBHOOK = str(get_env('TEST_WEBHOOK'))
    def __init__(self, DB, Queue):

        self.bot = Bot(token=self.TOKEN)
        self.dp = Dispatcher(storage=MemoryStorage()) 
        self.handler = Handlers(DB, Queue)
        self.config_handler()

    async def update_data(self, data):
        logger.info(f'Processed:{data.update_id}')
        await self.dp._process_update(self.bot, update=data)

    # set webhook
    async def webhook(self):
        # cert = FSInputFile('./cert/YOURPUBLIC.pem')
        # logger.info(cert)
        # logger.info(self.WEBHOOK)
        await self.bot.delete_webhook()
        webhook_info = await self.bot.set_webhook(url=self.WEBHOOK)
        if webhook_info :
            logger.info('webhook set succsesfully')
        else:
            raise Exception('webhook not set')
            
    # config bot handlers 
    def config_handler(self):
        self.dp.include_routers(self.handler.router)

