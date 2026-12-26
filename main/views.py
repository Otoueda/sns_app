from django.shortcuts import render,redirect, get_object_or_404
from.models import User


def home(request):
    return render(request, "main/home.html")

def postform(request):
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
    return render(request,"main/chat.html")

def room(request,room_id):
    return render(request,"main/room.html")

# Create your views here.
