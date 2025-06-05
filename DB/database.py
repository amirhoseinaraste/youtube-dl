# import packages
from pymongo import MongoClient
from utils.logger import setup_logger
logger = setup_logger('DB')
class DB:
    def __init__(self, DB_URI, DB_NAME):
        self.client = MongoClient(DB_URI)
        self.database = self.client[DB_NAME]

    # connect to db
    def connect_to_db(self):
        if self.client:
            logger.info(f"Connected to MongoDB  ✅ (Database: {self.database.name})")
        else:
            logger.info("Failed to connect to MongoDB  ❌")

    # disconnect db
    async def disconnect_db(self):
        self.client.close() 
        logger.info(f"Disconnected from MongoDB  ❌ (Database: {self.database.name})")

    async def collection(self, collection_name: str):
        collection = self.database.get_collection(collection_name)
        return collection