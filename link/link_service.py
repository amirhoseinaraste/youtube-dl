# import from files
from DB.database import DB
from model.content import Content
from bson import ObjectId
# import from packages

class LinkService:
    def __init__(self, DB: DB):
        self.content_model = DB.database.get_collection('Content')     
    # get all content
    def get_all_content(self):
        contents = self.content_model.find({})

    # get one content
    def get_content(self, key: str, value):

        # find user
        content = self.content_model.find_one({key: value})

        # if user exist return user else throw error
        if content:
            return content
        else:
            return None
        
    # add content to db
    def create_content(self, content: Content):
        create_New_Content = self.content_model.insert_one(content)
        content_id = create_New_Content.inserted_id
        print(f'created post: {content_id}')

        
    # update content 
    def update_content(self, update, id):
        updated_content = self.content_model.update_one({"_id": id}, {'$set': update})
        print('updated data')

         # if user was'nt updated
        if updated_content.modified_count == 0:
            raise Exception('No changes made to the content')
        
        return {'message' : 'content updated successfully'}
            
                
    def delete_content(self, id):
        deleted_content = self.content_model.delete_one({'_id': ObjectId(id)})
        if deleted_content.deleted_count ==1 :
            print(f'✅ Content with {id} deleted successfully.')
            return {'message': 'content deleted successfully'}
        else :
            raise Exception(f'⚠️ No content found with {id} to delete.')

        
        
