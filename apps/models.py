from django.db.models import Model, CharField, TextField, IntegerField


class Category(Model):
    name = CharField(max_length=255)


class Post(Model):
    userId = IntegerField()
    title = CharField(max_length=255)
    body = TextField()
