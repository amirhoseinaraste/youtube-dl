# mport from packages
import uvicorn
import threading 
import asyncio

# import from files
from app import App
from utils.get_env import get_env
from utils.logger import setup_logger
from downloader.instagram_downloader import Downloader
from Queue.worker.consumer import Consumer

logger = setup_logger ("server")

# run app on the server

class Server:
    HOST = get_env('HOST_PRODUCTION')
    PORT = get_env('PORT_PRODUCTION')
    def __init__(self):

        # init app
        self.app = App()
        self.server = self.app.app
        self.db = self.app.db
        self.worker = Consumer()

        self.downloader = Downloader(self.db)
        threading.Thread(target=self.downloader.updating_cookies, daemon= True).start()
        threading.Thread(
            target=lambda: asyncio.run(self.worker.consume_content()),
            name="ConsumerThread",
            daemon=True
        ).start()
    # run app on the server
    def run(self):
        logger.info('server running')
        uvicorn.run(self.server, host=self.HOST, port=int(self.PORT))

if __name__ == '__main__':
    app = Server()
    app.run()
