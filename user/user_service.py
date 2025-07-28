# import from packages 
from datetime import datetime, timedelta


# import from files
from DB.database import DB
from utils.logger import setup_logger
logger = setup_logger('uesr service')

class UserService:
    def __init__(self, DB : DB):
        self.user_model = DB.database.get_collection('User')

    def create_user(self, doc):
        create_user = self.user_model.insert_one(document=doc)
        User_ID = create_user.inserted_id
        print(f'created user: {User_ID}')

    def get_all_user(self):
        users = self.user_model.count_documents({})
        return users

    def get_user_by_id(self, id):
        user = self.user_model.find_one({'telegram_id': id})
        if user:
            return user
        else:
            return None
        
    def get_active_user(self, day):

        time = datetime.utcnow() - timedelta(days=int(day))

        active_users_count = self.user_model.distinct("_id", {
            "last_activity": {"$gte": time}
        })
        logger.info(active_users_count)
        return len(active_users_count)

    def update_user(self, update, id):
        update['updated_at'] = datetime.now()

        updated_user = self.user_model.update_one({'_id': id}, {'$set': update})

         # if user was'nt updated
        if updated_user.modified_count == 0:
            raise Exception('No changes made to the user')
        
        return 
            
                


