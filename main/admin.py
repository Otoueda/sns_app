from django.contrib import admin
from .models import Bookmark,Chat, ChatRoom, Comment, Hashtag, Like, Post, User

admin.site.register(User)
admin.site.register(Post)
admin.site.register(ChatRoom)
admin.site.register(Chat)
admin.site.register(Like)
admin.site.register(Comment)
admin.site.register(Hashtag)
admin.site.register(Bookmark)

