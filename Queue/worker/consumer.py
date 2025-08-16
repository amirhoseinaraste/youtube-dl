from ..producer import QueueProducer
from utils.get_env import get_env
from downloader.youtube_downloader import Downloader
import json
from DB.database import DB
from bot import TelBot
from sender.content_sender import Sender
import asyncio
from utils.logger import setup_logger
from aiogram.types import Update

logger = setup_logger('consumer')

class Consumer:
    def __init__(self, Queue, DB, BOT):
        self.producer = Queue
        self.downloader = Downloader(DB)
        self.sender_mudole = Sender(BOT, DB)
        logger.info('consumer connected')

    async def consume_content(self, count_request=1, delay=2):
        while True:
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
                        logger.info(f"🔄 Attempt {attempt} for content {content_id}")
                        result = self.downloader.content_downloader(content_id)
                        logger.info(f"📥 Download result: {result}")

                        if result == True: 
                            logger.info(f"✅ Download successful, sending content...")
                            await self.sender_mudole.send_content(content_id)
                            logger.info(f'Processed:{content_id}')
                            break
                        else:
                            logger.info(f"⚠️ Download failed or no files returned for {content_id}")
                        
                    except Exception as Inner_e:
                        logger.info(f'Error processing content {content_id}')
                        logger.info(f'⚠️ Attempt {attempt} failed for {content_id}')
                        logger.info(f'Error details: {str(Inner_e)}')



