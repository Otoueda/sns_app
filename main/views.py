from django.shortcuts import render
from .models import Post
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
    return render(request,"main/user.html")

def chat(request):
    return render(request,"main/chat.html")

def room(request,room_id):
    return render(request,"main/room.html")

# Create your views here.
