<<<<<<< HEAD
from django.shortcuts import get_object_or_404, render, redirect

from .models import ChatRoom, Chat, User

from django.shortcuts import render
=======
>>>>>>> ca42885 (途中)
from django.shortcuts import render,redirect, get_object_or_404
from.models import User, Post, ChatRoom, Chat

def home(request):
    return render(request, "main/home.html")

def postform(request):
    if request.method == "POST":
        Post.objects.create(
            text=request.POST.get("text"),
            image=request.POST.get("image"),
            post_by=request.user,
        )
        return render (request,"main/home.html")
        

    return render(request,"main/postform.html")

def user(request,user_id):
    account_user=User.objects.get(id=user_id)
    account_user=get_object_or_404(User,id=user_id)
    posts=account_user.posts.all()
    context={
        "account_user":account_user,
        "posts":posts,
    }
    return render(request,"main/user.html", context)

def chat(request):
    friends = User.objects.exclude(id=request.user.id)
    context = {"friends": friends}
    return render(request,"main/chat.html",context)

def chat_room(request, user_id):
    chat_partner = get_object_or_404(User, pk=user_id)
    if request.user == chat_partner:
        return redirect("chat_list")

    user1_id, user2_id = sorted([request.user.pk, chat_partner.pk])

    chat_room = ChatRoom.objects.get_or_create(user1_id=user1_id, user2_id=user2_id)

    if request.method == "POST":
        text = request.POST.get("text")
        Chat.objects.create(
            content=text,
            room=chat_room,
            sent_by=request.user,
        )
        return redirect("chat_room", user_id=chat_partner.pk)

    context = {
            "chat_partner":chat_partner
    }

    return render(request,"main/room.html", context)
    
    
    
    
