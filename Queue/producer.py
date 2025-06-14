# import from package
from redis import Redis

# import from files
from utils.get_env import get_env
from utils.logger import setup_logger
logger = setup_logger('QueueProducer')

class QueueProducer:
    def __init__(self):
        self.data_base = Redis(
            host=get_env('REDIS_HOST'),
            port=int(get_env('REDIS_PORT')),
            db=int(get_env('REDIS_DB_NUMBER')),
            #password=get_env('REDIS_PASSWORD'),
            decode_responses=True
        )
        # make sure redis is up and running

        self.data_base.ping()
        logger.info('Queue Conencted')

    # push to quue
    def push_queue(self, queue_name, message):
        # push to tail of the queue
        self.data_base.lpush(queue_name, message)
        logger.info('sent queue')

    # pop queue
    def pop_queue(self, queue_name):
        _, message_json = self.data_base.brpop(queue_name)
        return message_json
 