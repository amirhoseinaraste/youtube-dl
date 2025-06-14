# import package
from fastapi import FastAPI, Request
from aiogram.types import Update
import asyncio
import threading

# import files
from utils.get_env import get_env
from DB.database import DB
from bot import TelBot
from utils.error_handler import Error_Handler
from Queue.producer import QueueProducer
from Queue.worker.consumer import Consumer
from utils.logger import setup_logger
import json
logger = setup_logger('App')

# init app
class App:

    DB_URI = get_env('DB_URI_DEVELOP')
    DB_NAME = get_env('DB_NAME')

    def __init__(self):
        # config app
        self.app = FastAPI()
        self.db = DB(self.DB_URI, self.DB_NAME)
        self.queue = QueueProducer()
        self.bot = TelBot(self.db, self.queue)
        self.consumer = Consumer(self.queue, self.db, self.bot.bot)
    
        logger.info("FastAPI app is starting")
        # when app start runnig
        @self.app.on_event('startup')
        async def start_up():
            self.db.connect_to_db()

            self.start_multiple_consumers()

            await self.bot.webhook()
            

        # config webhook api
        @self.app.post('/webhook')
        async def webhook_update(request: Request): 
            req = await request.json()
            update = Update(**req)
            if update:
                logger.info(f'Processed:{update.update_id}')
                await self.bot.dp._process_update(self.bot.bot, update)

            return {'status': 'ok'}
    
        # when app shutdown
        @self.app.on_event('shutdown')
        async def stop():

            # disconnect db
            await self.db.disconnect_db()

    def start_multiple_consumers(self, num_workers=4):
        def run_consumer_in_thread():
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            try:
                loop.run_until_complete(self.consumer.consume_content(count_request=1, delay=2))
            finally:
                loop.close()

        for i in range(num_workers):
            thread = threading.Thread(target=run_consumer_in_thread, daemon=True)
            thread.start()
            logger.info(f"Consumer thread {i+1} started")
    async def run_worker(self):
        """Placeholder for running consumer directly (optional)."""
        await self.consumer.consume_content()
    # error handler
    def config_error_handler(self):
        error = Error_Handler()
        self.app.add_exception_handler(404, error.not_found_handler)
        self.app.add_exception_handler(400, error.bad_req_handler)
        self.app.add_exception_handler(500, error.intenal_server_error)




