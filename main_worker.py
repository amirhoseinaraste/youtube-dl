
# import from packages
import uvicorn
import asyncio
# import from files
from app_worker import AppWorker
from utils.get_env import get_env
from utils.logger import setup_logger

logger = setup_logger("server")

# run app on the server

class worker:

    def __init__(self):

        # init app
        self.server = AppWorker()

    # run app on the server
    def run(self):
        logger.info('server running')

        uvicorn.run(self.server.app, host="127.0.0.1", port=int('5000'), log_level='info')

if __name__ == '__main__':
    app = worker()
    app.run()

