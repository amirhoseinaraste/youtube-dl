# import package
from aiogram import Bot, Dispatcher
from aiogram.types import WebhookInfo, FSInputFile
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
    TOKEN = get_env('TOKEN')
    WEBHOOK: str = get_env('WEBHOOK')
    def __init__(self, DB, Queue):
        logger.info(self.TOKEN)
        self.bot = Bot(self.TOKEN)
        self.dp = Dispatcher(storage=MemoryStorage()) 
        self.handler = Handlers(DB, Queue)
        self.config_handler()

    # set webhook
    async def set_webhook(self):
        cert = FSInputFile('./cert/YOURPUBLIC.pem')
        logger.info(cert)
        logger.info(self.WEBHOOK)
        webhook_info = await self.bot.set_webhook(url=self.WEBHOOK, certificate= cert)
        if webhook_info :
            logger.info('webhook set succsesfully')
        else:
            raise Exception('webhook not set')
            
    # config bot handlers 
    def config_handler(self):
        self.dp.include_routers(self.handler.router)

