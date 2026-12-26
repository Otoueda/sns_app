from django.shortcuts import get_object_or_404, render, redirect

from .models import ChatRoom, Chat, User

def home(request):
    return render(request, "main/home.html")

def postform(request):
    return render(request,"main/postform.html")

def user(request,user_id):
    return render(request,"main/user.html")

def chat(request):
    return render(request,"main/chat.html")

def chat_room(request, user_id):
    chat_partner = get_object_or_404(User, pk=user_id)
    if request.user == chat_partner:
        return redirect("chat_list")

    user1_id, user2_id = sorted([request.user.pk, chat_partner.pk])

    chat_room = ChatRoom.objects.get_or_create(user1_id=user1_id, user2_id=user2_id)

    context = {
            "chat_partner":chat_partner
    }

    return render(request,"main/room.html", context)

    
    user1 = ChatRoom.user1
    user2 = ChatRoom.user2
    
    chat = Chat.objects.filter(room == chat_room)
    
    
    
    
