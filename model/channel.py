from mongoengine import Document, StringField, LazyReferenceField, BooleanField, ListField, DateTimeField, EmbeddedDocument, EmbeddedDocumentField
from datetime import datetime

class Channel(EmbeddedDocument):  
    name = StringField(required=True)
    channel_id = StringField(required=True)