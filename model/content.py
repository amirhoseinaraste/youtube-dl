from mongoengine import Document, StringField, LazyReferenceField, BooleanField, ListField, DateTimeField, EmbeddedDocument, EmbeddedDocumentField
from datetime import datetime

class Archive(EmbeddedDocument):  
    message_id = StringField(required=True)
    file_id = StringField(required=True)
    file_unique_id = StringField(required=True)
    type = StringField(required = True)

class Content(Document):
    message_id = StringField(required=True)
    link = StringField(required=True, unique=True)
    type = StringField(required=True)
    path = ListField(StringField(), default=list)  
    state = StringField(required=True, default='pending')
    archive = ListField(EmbeddedDocumentField(Archive), default=list)
    sender = ListField(LazyReferenceField("User", required=True))
    caption = StringField(default='')
    created_at = DateTimeField(default=datetime.now)
    updated_at = DateTimeField(default=datetime.now)
