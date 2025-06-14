
# mport from packages
import uvicorn
import asyncio
# import from files
from app import App
from utils.get_env import get_env
from utils.logger import setup_logger

logger = setup_logger ("server")

# run app on the server

class Server:
    HOST = str(get_env('HOST'))
    PORT = int(get_env('PORT'))
    def __init__(self):

        # init app
        self.server = App()

    # run app on the server
    def run(self):
        logger.info('server running')

        uvicorn.run(self.server.app, host=self.HOST, port=self.PORT, log_level='info')

if __name__ == '__main__':
    app = Server()
    app.run()

