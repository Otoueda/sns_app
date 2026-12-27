from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from .models import User, Post, ChatRoom, Chat


def home(request):
    posts = Post.objects.all()
    return render(request, "main/home.html", {"posts": posts})

def postform(request):
    if request.method == "POST":
        Post.objects.create(
            text=request.POST.get("text"),
            image=request.FILES.get("image"),
            post_by=request.user,
        )
        return redirect("home")
        

    return render(request,"main/postform.html")

def user(request,user_id):
    account_user=get_object_or_404(User,id=user_id)
    posts=account_user.posts.all()
    sort =request.GET.get("sort","new")
    if sort == "old":
        posts = posts.order_by("post_at")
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
    friends = User.objects.exclude(id=request.user.id)
    context = {"friends": friends}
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
    
    
    
    
