# import package
from fastapi import FastAPI, Request
from aiogram.types import Update


# import files
from utils.get_env import get_env
from DB.database import DB
from bot import TelBot
from utils.error_handler import Error_Handler
from Queue.producer import QueueProducer
from Queue.worker.consumer import Consumer
from router.router import Router
from utils.logger import setup_logger


logger = setup_logger('App')

# init app
class App:

    DB_URI = get_env('DB_URI_PRODUCTION')
    DB_NAME = get_env('DB_NAME')

    def __init__(self):
        # config app
        self.app = FastAPI()
        self.db = DB(self.DB_URI, self.DB_NAME)
        self.queue = QueueProducer()
        self.bot = TelBot(self.db, self.queue)
        self.consumer = Consumer(self.queue, self.db, self.bot.bot)
        self.router = Router(self.db)
        

        logger.info("FastAPI app is starting")
        # when app start runnig
        @self.app.on_event('startup')
        async def start_up():

            self.db.connect_to_db()

            self.config_router()

            await self.bot.webhook()

            


            
        # config webhook api
        @self.app.post('/webhook')
        async def webhook_update(request: Request): 
            req = await request.json()
            update = Update(**req)
            
            await self.bot.update_data(update)

            return {'status': 'ok'}
    
        # when app shutdown
        @self.app.on_event('shutdown')
        async def stop():

            # disconnect db
            await self.db.disconnect_db()
         # init error handler
        self.config_error_handler()
    # config router
    def config_router(self):
        logger.info('config router...')
        self.app.include_router(self.router.router, prefix='/api')
    # error handler
    def config_error_handler(self):
        error = Error_Handler()
        self.app.add_exception_handler(404, error.not_found_handler)
        self.app.add_exception_handler(400, error.bad_req_handler)
        self.app.add_exception_handler(500, error.intenal_server_error)




