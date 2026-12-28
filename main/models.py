from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    pass

class Hashtag(models.Model):
    name = models.CharField(verbose_name="ハッシュタグ",max_length=20,unique=True)

class Post(models.Model):
    text    = models.TextField(verbose_name="本文",max_length=200)
    image   = models.ImageField(verbose_name="投稿画像",upload_to="posts/")
    post_by = models.ForeignKey(User,on_delete=models.CASCADE,related_name="posts")
    post_at = models.DateTimeField(auto_now_add=True)
    hashtag = models.ManyToManyField(Hashtag, verbose_name="ハッシュタグ", related_name="posts")

    class Meta:
        ordering = ["-post_at"]  # post_at の降順（新しい順）


class ChatRoom(models.Model):
    user1 = models.ForeignKey(
        User,
        verbose_name="ユーザー１",
        on_delete=models.CASCADE,
        related_name="user1"
    )
    user2 = models.ForeignKey(
        User,
        verbose_name="ユーザー２",
        on_delete=models.CASCADE,
        related_name="user2"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user1", "user2"],
                name="unique_chat_room",
            ),
            models.CheckConstraint(
                check=models.Q(user1__lt=models.F("user2")),
                name="ordered_chat_room_users",
            ),
        ]

class Chat(models.Model):
    content = models.TextField(max_length=500)
    chat_at = models.DateTimeField(auto_now_add=True)
    room    = models.ForeignKey(
        ChatRoom,
        on_delete=models.CASCADE,
        related_name="chats"
    )
    sent_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="chat"
    )


class Like(models.Model):
    like_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="like_posts"
    )
    like_to = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="likes"
    )

    class Meta:
            constraints = [
                models.UniqueConstraint(
                    fields=["like_by", "like_to"],
                    name="unique_like",
                ),
            ]

class Comment(models.Model):
    content=models.TextField(max_length=500)
    chat_at = models.DateTimeField(auto_now_add=True)
    sent_by = models.ForeignKey(
            User,
            on_delete=models.CASCADE,
            related_name="comment"
        )
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments"
    )
class Reply(models.Model):
    child_message = models.ForeignKey(
        Comment, related_name="reply_from_child_message", on_delete=models.CASCADE
    )
    parent_message = models.ForeignKey(
        Comment, related_name="reply_from_parent_message", on_delete=models.CASCADE
    )
class Meta:
        constraints = [
            models.UniqueConstraint(fields=["post", "id"],
                name="comment_post_id_uniq",
            ),
            models.CheckConstraint(
                check=models.Q(parent__lt=models.F("id")),
                name="comment_parent_before_child",
            ),
        ]
class Bookmark(models.Model):
    bookmark_by = models.ForeignKey(
             User,
             on_delete=models.CASCADE,
             related_name="bookmark_user",
         )
    bookmark_to= models.ForeignKey(
             Post,
             on_delete=models.CASCADE,
             related_name="bookmarks_posts"
        )
    
