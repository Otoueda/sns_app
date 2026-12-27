from django.urls import path

from . import views

urlpatterns = [
    path("home",views.home,name="home"),
    path("postform",views.postform,name="postform"),
    path("user/<int:user_id>",views.user,name="user"),
    path("chat",views.chat,name="chat"),
    path('post/<int:post_id>/like', views.like, name='like'),
    path("room/<int:user_id>",views.chat_room,name="room"),
]