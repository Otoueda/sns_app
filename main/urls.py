from django.urls import path

from . import views

urlpatterns = [
    path("home/",views.home,name="home"),
    path("postform/",views.postform,name="postform"),
    path("user/<int:user_id>",views.user,name="user"),
    path("chat/",views.chat,name="chat"),
    # 検索用のURL（アクセスすると検索結果が返ってくる）
    path("chat/search/", views.user_search, name="user_search"),
    path('post/<int:post_id>/like', views.like, name='like'),
    path("room/<int:user_id>",views.chat_room,name="room"),
    path("comment/<int:post_id>",views.comment,name="comment"),
    path("hashtag/search/",views.hashtag_search,name="hashtag_search"),
    path("bookmark/<int:post_id>",views.bookmark,name="bookmark"),
    path("comment_async/<int:post_id>",views.comment_async,name="comment_async"),
]