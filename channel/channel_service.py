# import from files
from DB.database import DB
from model.channel import Channel

# import from packages


class Channel_Service:
    def __init__(self, DB: DB):
        self.channel_model = DB.database.get_collection('Channel')

    def get_channel_list(self):
        return self.channel_model.find({})
    
    def create_channel(self, channel_data: Channel):
        create_channel = self.channel_model.insert_one(channel_data)
        id = create_channel.inserted_id
        print(f'channel create {id}')
