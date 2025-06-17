from ..producer import QueueProducer
from utils.get_env import get_env
from downloader.instagram_downloader import Downloader
import json
from DB.database import DB
from bot import TelBot
from sender.content_sender import Sender
import asyncio
from utils.logger import setup_logger
from aiogram.types import Update

logger = setup_logger('Consumer')

# requeue


# check sission

class Consumer:
    def __init__(self, Queue, DB, BOT):

        self.producer = Queue

        self.downloader = Downloader(DB)
        self.sender_mudole = Sender(BOT, DB)
        logger.info('consumer connected')


    async def consume_content(self, count_request=1, delay=2):
        while True:
            try:
                batch = []
                for _ in range(count_request):
                    message_json = self.producer.pop_queue('content')
                    if message_json: 
                        content_id = json.loads(message_json)
                        batch.append(content_id)
                if not batch:
                    await asyncio.sleep(delay)
                    logger.info('batch')
                    continue
                for content_id in batch:
                    retry_limit = 3 
                    for attempt in range(1, retry_limit + 1):
                        try:
                            result = self.downloader.content_downloader(content_id)

                            if  result  is True :
                                await self.sender_mudole.send_content(content_id)
                                logger.info(f'Processed:{content_id}')
                                break
                            
                        except Exception as Inner_e:
                            logger.info(f'Error processing content {content_id}')
                            logger.info(f'⚠️ Attempt {attempt} failed for {content_id}')
                    else:
                        await self.sender_mudole.send_error(content_id)
                logger.info(f"Batch of {len(batch)} processed. Waiting {delay} seconds...")

                await asyncio.sleep(delay)

            except Exception as e:
                print(f"Unexpected error: {e}")
                await asyncio.sleep(delay)

    # async def consume_updates(self):
    #     while True:
    #         try:
    #             get_update = self.producer.pop_queue('telegram_updates')
    #             if get_update:
    #                 update = Update(**json.loads(get_update))
    #                 logger.info(f'Processed:{update.update_id}')
    #                 await self.tel_bot.dp._process_update(self.tel_bot.bot, update)

    #         except Exception as e:
    #             logger.error(f"Telegram consumer error: {e}")
    #         await asyncio.sleep(0.1)
from Queue.producer import QueueProducer
from utils.get_env import get_env
from downloader.instagram_downloader import Downloader
import json
from DB.database import DB
from bot import TelBot
from sender.content_sender import Sender
import asyncio
from utils.logger import setup_logger
from aiogram.types import Update
logger = setup_logger('Consumer')
# requeue

# check sission





    # async def consume_updates(self):
    #     while True:
    #         try:
    #             get_update = self.producer.pop_queue('telegram_updates')
    #             if get_update:
    #                 update = Update(**json.loads(get_update))
    #                 logger.info(f'Processed:{update.update_id}')
    #                 await self.tel_bot.dp._process_update(self.tel_bot.bot, update)

    #         except Exception as e:
    #             logger.error(f"Telegram consumer error: {e}")
    #         await asyncio.sleep(0.1)
