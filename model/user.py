from mongoengine import Document, StringField, BooleanField, ListField, DateTimeField, LazyReferenceField
from datetime import datetime

class User(Document):  
    first_name = StringField(required=True)
    last_name = StringField(required=True)
    telegram_id = StringField(required=True)
    created_at = DateTimeField(default=datetime.now)
    updated_at = DateTimeField(default=datetime.now)
    content = ListField(LazyReferenceField('Content', requrired = True))
    last_activity = DateTimeField(default=datetime.now)
    link_timestamps = ListField(DateTimeField(), default=list)

