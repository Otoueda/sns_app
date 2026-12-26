from django.shortcuts import render
from .models import Post

def home(request):
    posts = Post.objects.all()
    return render(request, "main/home.html", {"posts": posts})

def postform(request):
    return render(request,"main/postform.html")

def user(request,user_id):
    return render(request,"main/user.html")

def chat(request):
    return render(request,"main/chat.html")

def room(request,room_id):
    return render(request,"main/room.html")

# Create your views here.
