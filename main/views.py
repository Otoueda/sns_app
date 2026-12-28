from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import User, Post, Like, ChatRoom, Chat, Comment, Hashtag,Bookmark
from django.urls import reverse
from django.db.models import Count


def home(request):
    posts = Post.objects.all()
    liked_post_ids = Like.objects.filter(like_by=request.user).values_list(
        "like_to_id", flat=True
    )
    bookmarked_post_ids = Bookmark.objects.filter(bookmark_by=request.user).values_list(
        "bookmark_to_id", flat=True
    )
    context = {
        "posts" : posts,
        "liked_post_ids" : liked_post_ids,
        "bookmarked_post_ids" : bookmarked_post_ids,
    }
    return render(request, "main/home.html", context)

def postform(request):
    if request.method == "POST":
        tag_inputs = request.POST.getlist("hashtags")
        tag_list = []
        for tag_input in tag_inputs:
            hashtag, _ = Hashtag.objects.get_or_create(
                name=tag_input
            )
            tag_list.append(hashtag)
        post = Post.objects.create(
            text=request.POST.get("text"),
            image=request.FILES.get("image"),
            post_by=request.user,
        ).hashtag.set(tag_list)
            
        return redirect("home")   

    return render(request,"main/postform.html")

def user(request,user_id):
    account_user=get_object_or_404(User,id=user_id)
    posts=account_user.posts.all()
    posts = Post.objects.filter(post_by=account_user).annotate(
        like_count=Count("likes")
    )
    sort =request.GET.get("sort","new")
    if sort == "popular":
        posts = posts.order_by("-like_count", "-post_at")
    elif sort == "old":
        posts = posts.order_by("post_at")
    elif sort == "bookmark":
        posts = Post.objects.filter(bookmarks_posts__bookmark_by=account_user)
    else:
        sort = "new"
        posts = posts.order_by("-post_at")
    context={
        "account_user":account_user,
        "posts":posts,
        "sort":sort,
    }
    return render(request,"main/user.html", context)

def chat(request):
    keyword = request.GET.get("q", "").strip()
    friends = User.objects.exclude(id=request.user.id)
    if keyword:
        friends = friends.filter(username__icontains=keyword)
    context = {
        "friends": friends,
        "keyword":keyword,
        }
    return render(request,"main/chat.html",context)

def chat_room(request, user_id):
    chat_partner = get_object_or_404(User, pk=user_id)
    if request.user == chat_partner:
        return redirect("chat")

    user1_id, user2_id = sorted([request.user.pk, chat_partner.pk])

    chat_room, _ = ChatRoom.objects.get_or_create(user1_id=user1_id, user2_id=user2_id)

    text = ""
    error = None

    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        if not text:
            error = "チャットを入力してください。"
        elif len(text) > 500:
            error = "チャットが長すぎます。"
        else:    
            Chat.objects.create(
                content=text,
                room=chat_room,
                sent_by=request.user,
            )
        return redirect("room", user_id=chat_partner.pk)

    chats = chat_room.chats.all()
    context = {
        "chat_partner": chat_partner,
        "chats": chats,
        "text": text,
        "error": error,
    }

    return render(request,"main/room.html", context)

@login_required
@require_POST
def like(request,post_id):
    post = get_object_or_404(Post,pk=post_id)
    likes = Like.objects.filter(like_by=request.user, like_to=post)
    if likes.exists():
        likes.delete()
        is_liked = False
    else:
        Like.objects.create(like_by=request.user, like_to=post)
        is_liked = True

    # Json形式のデータを返す
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(
            {
                "is_liked": is_liked,
                "like_count": post.likes.count(),
            }
        )
    return redirect("home")

@login_required
def user_search(request):
    keyword = request.GET.get("q", "").strip()
    friends = User.objects.exclude(id=request.user.id)
    if keyword:
        friends = friends.filter(username__icontains=keyword)

    results = []

    for user in friends:
        results.append(
            {
                "username":user.username,
                "url": reverse("room", args=[user.pk]), # reverse：urlを返してくれる
            }
        )
    return JsonResponse({"users":results})

@login_required
def hashtag_search(request):
    keyword = request.GET.get("q", "").strip()

    posts = Post.objects.all()

    if keyword:
        posts = posts.filter(hashtag__name__icontains=keyword).distinct()

    liked_posts_ids = Like.objects.filter(
        like_by=request.user
    ).values_list("like_to_id", flat=True)

    results = []

    for post in posts:
        results.append(
            {
                "id":post.pk,
                "username":post.post_by.username,
                "text":post.text,
                "image":post.image.url if post.image else None,
                "hashtag":[tag.name for tag in post.hashtag.all()], # リスト内包表記
                "like_count":post.likes.count(),
                "is_liked":post.pk in liked_posts_ids,
                "url": reverse("comment", args=[post.pk]),
                "like_url": reverse("like", args=[post.pk]),
                "user_url":reverse("user", args=[post.post_by.pk]),
            }
        )
    return JsonResponse({
        "posts":results,
        "keyword":keyword,
        })

@login_required
def comment(request, post_id):
    post=get_object_or_404(Post,id=post_id)
    comments = Comment.objects.filter(post=post).order_by("chat_at")
    context = {
        "post": post,
        "comments":comments,
    }
    return render(request, "main/comment.html", context)

@login_required
def bookmark(request, post_id):
    post = get_object_or_404(Post,pk=post_id)
    bookmarks = Bookmark.objects.filter(bookmark_by=request.user, bookmark_to=post)
    if bookmarks.exists():
        bookmarks.delete()
        is_bookmarked = False
    else:
        Bookmark.objects.create(bookmark_by=request.user, bookmark_to=post)
        is_bookmarked = True
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(
            {
                "is_bookmarked": is_bookmarked,
            }
        )
    return redirect("home")

@login_required
@require_POST
def comment_async(request,post_id):
    post = get_object_or_404(Post,pk=post_id)
    content = request.POST["comment"]
    Comment.objects.create(
        content=content,
        sent_by=request.user,
        post=post,
    )
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(
            {
            "text":content,
            "sent_by":request.user.username,
            }
        )
    return redirect("comment",post_id=post.pk)



